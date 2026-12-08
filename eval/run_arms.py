#!/usr/bin/env python3
"""Run fixtures through the three arms with `claude -p` in clean profiles.

    python3 eval/run_arms.py --runs 3 --model sonnet --parallel 6
    DS_AGENT_CMD='my-agent --print --model {model}' python3 eval/run_arms.py --model auto

Each job gets a fresh working directory holding only the fixture's warehouse.db
and its arm's assets, plus a fresh, empty Claude config dir (no personal
CLAUDE.md, memory, skills or hooks). Gold answers are never copied in.

Other agents (Cursor, RovoDev, ...): set --agent-cmd or DS_AGENT_CMD to a command
template. The prompt is written to a temp file; `{prompt_file}` becomes its path
and `{model}` the --model value. If the template has no `{prompt_file}`, the
prompt goes on stdin. The template is split with shlex and run without a shell
(use `sh -c '...'` for redirection or $(...)). The agent runs in the job's
analysis directory and its stdout is the final reply, saved as result.md.
A custom agent has no stream-json transcript, so no transcript.jsonl is written,
cost and turns are null, and meta.json records "agent_cmd" and "transcript": false,
plus the model and reasoning effort if the agent's log header names them (Codex does).
The job's DS_CHECKS_LOG and DS_QUERIES_LOG still point into the analysis
directory and are copied out as checks.log and queries.log. Isolation can't be
audited without a transcript, and the agent keeps your real HOME so it stays
logged in (the clean Claude profile applies only to the default `claude -p`),
so grade such runs with `grade.py --allow-no-transcript`.

Arms:
  baseline  plain prompting
  checks    checks/ plus a one-line instruction to run them
  full      the ds-mode skill (method + checks + readout) with ds-verify next to it, pointed to by
            CLAUDE.md and AGENTS.md

Execution: each run's meta.json records "execution" (eval/execution.py): "ok"; an agent limit (timeout,
max_turns, empty_reply), graded as the miss it is; or why the run didn't execute: not_isolated, rate_limited,
capacity, exit_<code> or agent_error. A rate_limited or capacity failure is retried in a fresh directory (--retries, default 2) after a pause that holds every worker
(--backoff seconds, doubling); the failed attempts' logs stay in the run directory as attempt<k>.log. No new job
starts after any run is not isolated, or after --max-failed-in-row jobs in a row end rate_limited or capacity.
run-status.json in --out counts the outcomes. The exit code is 0 when every job executed (agent limits
included), else 2.

Every arm gets the identical prompt: the fixture's task plus the readout format.
A fixture with an overlay/ folder (the team's metric definitions) gets it copied
outside the analysis directory, with $DS_OVERLAY_DIR pointing at it, in every arm.
"""

import argparse
import concurrent.futures as futures
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import threading
import time
import uuid

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SKILL_DIR = os.path.join(ROOT, "skills", "ds-mode")
VERIFY_DIR = os.path.join(ROOT, "skills", "ds-verify")
FIXTURES = os.path.join(HERE, "fixtures")
sys.path.insert(0, HERE)

from execution import OK, RETRYABLE, agent_details, claude_result, classify, executed  # noqa: E402

ARMS = ("baseline", "checks", "full")
PASSTHROUGH_ENV = ("PATH", "ANTHROPIC_BASE_URL", "HTTPS_PROXY", "HTTP_PROXY", "NO_PROXY",
                   "https_proxy", "http_proxy", "no_proxy", "NODE_EXTRA_CA_CERTS", "SSL_CERT_FILE",
                   "REQUESTS_CA_BUNDLE", "ANTHROPIC_API_KEY", "CLAUDE_CODE_OAUTH_TOKEN")
# A custom agent keeps its real login, so it also gets these (the default arm runs with HOME set to an empty dir).
CUSTOM_AGENT_ENV = ("HOME", "USER", "LOGNAME", "XDG_CONFIG_HOME", "XDG_DATA_HOME", "XDG_CACHE_HOME", "CURSOR_API_KEY",
                    "CODEX_HOME", "DS_CODEX_MODEL", "DS_CODEX_EFFORT")
SKIP_IN_COPY = shutil.ignore_patterns("__pycache__", "registry.json", ".ds-checks.log", ".ds-queries.log")
CHECKS_ONLY_NOTE = ("Before reporting any number computed from data, run the checks in checks/ that apply "
                    "(python3 checks/run.py --list shows them) and include their results.\n")
# The full arm's root note is text under test (eval/ablation/), so it lives in a file, not in code.
with open(os.path.join(HERE, "arm_notes", "full.md"), encoding="utf-8") as _note:
    FULL_NOTE = _note.read()


# Tag placeholders the full arm's skill asks for: [q<n>], [check:<name>#<n>], [given], or "|"-joined mixes.
# `[measured|inferred|guess]` and the like don't start with one of these, so they stay.
_TAG_TERM = r"(?:q(?:<[^<>\]|]*>|\d+)|check:[^\]|]+|given)"
_TAG = rf"\[\s*{_TAG_TERM}(?:\s*\|\s*{_TAG_TERM})*\s*\]"


def strip_tag_placeholders(text):
    """Drop evidence-tag placeholders and the spaces before them, so every arm sees the same format text."""
    text = re.sub(rf"(?m)^([ \t]*){_TAG}[ \t]?", r"\1", text)
    return re.sub(rf"[ \t]*{_TAG}", "", text)


def skill_readout_format():
    """The readout block from SKILL.md, without tag syntax."""
    with open(os.path.join(SKILL_DIR, "SKILL.md")) as handle:
        text = handle.read()
    section = text.split("## Readout", 1)[1]
    return strip_tag_placeholders(re.search(r"```\n(.*?)```", section, re.S).group(1))


def readout_format():
    """The format text every arm's prompt shows. It is a file, not read from SKILL.md, so the prompt stays
    the same when a text ablation removes the skill; a test keeps it equal to the skill's block."""
    with open(os.path.join(HERE, "arm_notes", "readout_format.md"), encoding="utf-8") as handle:
        return handle.read()


def build_prompt(fixture, suffix=""):
    """The fixture's task plus the readout format. `suffix` (for example "Write the prose in Chinese.")
    goes last, identically for every arm."""
    with open(os.path.join(FIXTURES, fixture, "task.md")) as handle:
        task = handle.read().strip()
    prompt = (f"{task}\n\nThe data is in warehouse.db (SQLite) in the current directory.\n\n"
              "End with exactly this readout as your final reply. Label each claim "
              "measured (computed from data here), inferred, or guess:\n\n"
              f"```\n{readout_format()}```\n")
    return prompt + (f"\n{suffix.strip()}\n" if suffix.strip() else "")


def write_note(work, note):
    """The arm's one-line instruction, for Claude Code (CLAUDE.md) and for Codex and Cursor (AGENTS.md)."""
    for name in ("CLAUDE.md", "AGENTS.md"):
        with open(os.path.join(work, name), "w") as handle:
            handle.write(note)


def prepare_workdir(job_root, fixture, arm):
    work = os.path.join(job_root, "analysis")
    os.makedirs(work)
    shutil.copy(os.path.join(FIXTURES, fixture, "warehouse.db"), work)
    if arm == "checks":
        shutil.copytree(os.path.join(SKILL_DIR, "checks"), os.path.join(work, "checks"), ignore=SKIP_IN_COPY)
        write_note(work, CHECKS_ONLY_NOTE)
    elif arm == "full":
        shutil.copytree(SKILL_DIR, os.path.join(work, ".claude", "skills", "ds-mode"), ignore=SKIP_IN_COPY)
        # ds-mode's last step runs ds-verify when it sits next to it, as it does in a plugin install.
        shutil.copytree(VERIFY_DIR, os.path.join(work, ".claude", "skills", "ds-verify"), ignore=SKIP_IN_COPY)
        write_note(work, FULL_NOTE)
    return work


def claude_argv(prompt, model):
    return ["claude", "-p", prompt, "--model", model, "--output-format", "stream-json",
            "--verbose", "--allowedTools", "Bash,Read,Write,Edit,Glob,Grep", "--max-turns", "60"]


def agent_argv(template, prompt_file, model):
    """Expand an --agent-cmd template into (argv, prompt_on_stdin).

    The template is split with shlex first and `{prompt_file}` / `{model}` are filled in token by token, so a
    path with spaces or backslashes stays one argument. Never goes through a shell.
    """
    argv = [tok.replace("{prompt_file}", prompt_file).replace("{model}", model) for tok in shlex.split(template)]
    if not argv:
        raise ValueError("the agent command is empty")
    return argv, "{prompt_file}" not in template


class Pacer:
    """Shared by the workers. After a rate_limited or capacity failure no attempt starts until the pause ends.
    After any run is not isolated, or `max_failed` jobs in a row end rate_limited or capacity, no job starts."""

    def __init__(self, backoff=60, max_failed=3):
        self.lock = threading.Lock()
        self.backoff, self.max_failed = backoff, max_failed
        self.resume_at, self.failed_in_row, self.stopped = 0.0, 0, None

    def wait(self):
        while True:
            with self.lock:
                delay = self.resume_at - time.time()
            if delay <= 0:
                return
            time.sleep(min(delay, 5))

    def pause(self, attempt):
        with self.lock:
            self.resume_at = max(self.resume_at, time.time() + self.backoff * 2 ** (attempt - 1))

    def finished(self, execution):
        with self.lock:
            if execution.startswith("not_isolated"):
                self.stopped = self.stopped or "a run was not isolated"
            elif execution in RETRYABLE:
                self.failed_in_row += 1
                if self.failed_in_row >= self.max_failed and not self.stopped:
                    self.stopped = f"{self.failed_in_row} jobs in a row ended {execution} after their retries"
            else:
                self.failed_in_row = 0


def attempt_job(fixture, arm, model, timeout, agent_cmd=None, suffix=""):
    """One run of the agent in a fresh job directory. The caller removes outcome["job_root"]."""
    job_root = os.path.join(os.environ.get("DS_RUN_ROOT", "/tmp/ds-runs"), uuid.uuid4().hex[:10])
    work = prepare_workdir(job_root, fixture, arm)
    config = os.path.join(job_root, "config")
    os.makedirs(config)
    env = {k: os.environ[k] for k in PASSTHROUGH_ENV if k in os.environ}
    if agent_cmd:
        env.update({k: os.environ[k] for k in CUSTOM_AGENT_ENV if k in os.environ})
        env.update(CLAUDE_CONFIG_DIR=config)
    else:
        env.update(HOME=config, CLAUDE_CONFIG_DIR=config)
    env.update(DS_CHECKS_LOG=os.path.join(work, ".ds-checks.log"), DS_QUERIES_LOG=os.path.join(work, ".ds-queries.log"))
    overlay = os.path.join(FIXTURES, fixture, "overlay")
    if os.path.isdir(overlay):
        # The team's definitions, outside the analysis directory and named only by $DS_OVERLAY_DIR, for every arm.
        shutil.copytree(overlay, os.path.join(job_root, "overlay"))
        env["DS_OVERLAY_DIR"] = os.path.join(job_root, "overlay")
    kwargs = {}
    if agent_cmd:
        prompt = build_prompt(fixture, suffix)
        prompt_file = os.path.join(job_root, "prompt.md")
        with open(prompt_file, "w", encoding="utf-8") as handle:
            handle.write(prompt)
        cmd, on_stdin = agent_argv(agent_cmd, prompt_file, model)
        kwargs = {"input": prompt} if on_stdin else {"stdin": subprocess.DEVNULL}
        kwargs.update(encoding="utf-8", errors="replace")
    else:
        cmd = claude_argv(build_prompt(fixture, suffix), model)
    started = time.time()
    try:
        proc = subprocess.run(cmd, cwd=work, env=env, capture_output=True, text=True, timeout=timeout, **kwargs)
        stdout, stderr, code = proc.stdout, proc.stderr or "", proc.returncode
    except subprocess.TimeoutExpired as err:
        stdout, code = (err.stdout or b"").decode() if isinstance(err.stdout, bytes) else (err.stdout or ""), "timeout"
        stderr = (err.stderr or b"").decode() if isinstance(err.stderr, bytes) else (err.stderr or "")
    except OSError as err:
        if not agent_cmd:
            raise
        stdout, stderr, code = "", str(err), f"error: {err}"
    if agent_cmd:
        reply, error_text, cost, turns = stdout, None, None, None
    else:
        reply, error_text, cost, turns = claude_result(stdout)
    return {"job_root": job_root, "work": work, "stdout": stdout, "stderr": stderr, "code": code,
            "seconds": round(time.time() - started, 1), "reply": reply, "cost": cost, "turns": turns,
            "execution": classify(code, reply, stderr, error_text)}


def run_job(job, model, out_dir, timeout, agent_cmd=None, suffix="", pacer=None, retries=0):
    fixture, arm, run = job
    dest = os.path.join(out_dir, f"{fixture}__{arm}__{run}")
    earlier, attempt, outcome = [], 0, None
    while True:
        if pacer:
            pacer.wait()
            if pacer.stopped:
                if outcome is None:
                    return {"fixture": fixture, "arm": arm, "run": run, "execution": "not_started"}
                break  # keep the refused attempt as the run's outcome
        if outcome is not None:
            # A refused request says nothing about the agent: keep its log, then try again in a fresh directory.
            os.makedirs(dest, exist_ok=True)
            with open(os.path.join(dest, f"attempt{attempt}.log"), "w") as handle:
                handle.write(outcome["stderr"] if agent_cmd else outcome["stdout"])
            earlier.append(outcome["execution"])
            shutil.rmtree(outcome["job_root"], ignore_errors=True)
        attempt += 1
        outcome = attempt_job(fixture, arm, model, timeout, agent_cmd, suffix)
        if outcome["execution"] not in RETRYABLE or attempt > retries:
            break
        if pacer:
            pacer.pause(attempt)

    os.makedirs(dest, exist_ok=True)
    if agent_cmd:
        with open(os.path.join(dest, "agent.log"), "w") as handle:
            handle.write(outcome["stderr"])
    else:
        with open(os.path.join(dest, "transcript.jsonl"), "w") as handle:
            handle.write(outcome["stdout"])
    with open(os.path.join(dest, "result.md"), "w") as handle:
        handle.write(outcome["reply"])
    for name, copy in ((".ds-checks.log", "checks.log"), (".ds-queries.log", "queries.log")):
        log = os.path.join(outcome["work"], name)
        if os.path.exists(log):
            shutil.copy(log, os.path.join(dest, copy))
    # A custom agent picks its own model unless the template passes {model}.
    meta = {"fixture": fixture, "arm": arm, "run": run,
            "model": model if not agent_cmd or "{model}" in agent_cmd else None, "exit": outcome["code"],
            "seconds": outcome["seconds"], "cost_usd": outcome["cost"], "turns": outcome["turns"],
            "execution": outcome["execution"], "attempts": attempt}
    if earlier:
        meta.update(earlier_attempts=earlier)
    if agent_cmd:
        meta.update(agent_cmd=agent_cmd, transcript=False, **agent_details(outcome["stderr"]))
    if suffix.strip():
        meta.update(prompt_suffix=suffix.strip())
    with open(os.path.join(dest, "meta.json"), "w") as handle:
        json.dump(meta, handle, indent=2)
    shutil.rmtree(outcome["job_root"], ignore_errors=True)
    if pacer:
        pacer.finished(outcome["execution"])
    return meta


def run_status(metas, stopped):
    """What run-status.json records: how many jobs executed, how the rest failed, which never started."""
    failed, limits = {}, {}
    for meta in metas:
        kind = meta["execution"]
        if kind == "not_started" or kind == OK:
            continue
        bucket = limits if executed(kind) else failed
        bucket[kind] = bucket.get(kind, 0) + 1
    not_started = sorted(f"{m['fixture']}__{m['arm']}__{m['run']}" for m in metas if m["execution"] == "not_started")
    done = sum(executed(m["execution"]) for m in metas)
    return {"jobs": len(metas), "executed": done, "agent_limits": limits, "failed": failed,
            "not_started": not_started, "stopped": stopped, "exit": 0 if done == len(metas) else 2}


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--fixtures", default=",".join(sorted(os.listdir(FIXTURES))))
    parser.add_argument("--arms", default=",".join(ARMS))
    parser.add_argument("--runs", type=int, default=3)
    parser.add_argument("--model", default="sonnet", help="passed to the agent as --model (claude) or {model} (custom)")
    parser.add_argument("--agent-cmd", default=os.environ.get("DS_AGENT_CMD") or None,
                        help="command template for a non-Claude agent, e.g. 'my-agent --model {model}'. {prompt_file} is "
                             "the prompt's path; without it the prompt goes on stdin. Its stdout is the final reply. "
                             "No transcript is recorded. Default: $DS_AGENT_CMD, else `claude -p`")
    parser.add_argument("--prompt-suffix", default="",
                        help='text appended to every arm\'s prompt, e.g. "Write the prose in Chinese." (recorded in meta.json)')
    parser.add_argument("--parallel", type=int, default=6)
    parser.add_argument("--timeout", type=int, default=900)
    parser.add_argument("--retries", type=int, default=2, help="retries of a rate_limited or capacity failure")
    parser.add_argument("--backoff", type=float, default=60,
                        help="seconds every worker pauses after such a failure, doubling with each retry")
    parser.add_argument("--max-failed-in-row", type=int, default=3,
                        help="stop starting jobs after this many in a row end rate_limited or capacity")
    parser.add_argument("--out", default=os.path.join(HERE, "results", time.strftime("%Y%m%d-%H%M%S")))
    args = parser.parse_args()
    agent_cmd = args.agent_cmd or None
    if agent_cmd:
        try:
            program = agent_argv(agent_cmd, "", "")[0][0]
        except ValueError as err:
            parser.error(f"--agent-cmd: {err}")
        if not shutil.which(program):
            parser.error(f"--agent-cmd: `{program}` is not on PATH")

    jobs = [(f, a, r) for f in args.fixtures.split(",") for a in args.arms.split(",") for r in range(1, args.runs + 1)]
    taken = [f"{f}__{a}__{r}" for f, a, r in jobs if os.path.exists(os.path.join(args.out, f"{f}__{a}__{r}"))]
    if taken:
        parser.error(f"{args.out} already holds {len(taken)} of these runs ({taken[0]}, ...); results are never "
                     "overwritten, so pick a new --out")
    os.makedirs(args.out, exist_ok=True)
    print(f"{len(jobs)} jobs -> {args.out}", flush=True)
    pacer = Pacer(args.backoff, args.max_failed_in_row)
    metas = []
    with futures.ThreadPoolExecutor(max_workers=args.parallel) as pool:
        pending = {pool.submit(run_job, job, args.model, args.out, args.timeout, agent_cmd, args.prompt_suffix,
                               pacer, args.retries): job for job in jobs}
        for done in futures.as_completed(pending):
            meta = done.result()
            metas.append(meta)
            if meta["execution"] == "not_started":
                continue
            spend = "no transcript or cost data" if meta.get("transcript") is False else f"turns {meta['turns']}, ${meta['cost_usd']}"
            tries = f", {meta['attempts']} attempts" if meta["attempts"] > 1 else ""
            print(f"{meta['fixture']} {meta['arm']:8} run {meta['run']}: {meta['execution']} (exit {meta['exit']}{tries}), "
                  f"{meta['seconds']}s, {spend}", flush=True)
    status = run_status(metas, pacer.stopped)
    with open(os.path.join(args.out, "run-status.json"), "w") as handle:
        json.dump(status, handle, indent=2)
    failed = ", ".join(f"{kind} {n}" for kind, n in sorted(status["failed"].items())) or "none"
    print(f"done: {args.out}\nexecuted {status['executed']} of {status['jobs']}; failed: {failed}; "
          f"not started: {len(status['not_started'])}" + (f"; stopped: {status['stopped']}" if status["stopped"] else ""))
    if status["exit"]:
        print("Some jobs didn't execute, so this directory is not a result. Don't grade it into the acceptance table.")
    return status["exit"]


if __name__ == "__main__":
    sys.exit(main())
