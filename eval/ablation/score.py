#!/usr/bin/env python3
"""Score an ablation: gold grade, ds-verify probe, transcript leak audit, blinded judge, prune rule.

    python3 eval/ablation/score.py --cond A=<results dir> --cond B=<dir> --cond C=<dir> \
        --judge-model opus --out <dir> [--seed 7]

Each results directory comes from run_arms.py --arms full in that condition's checkout. Per run:
  gold     5 points when eval/grade.py marks it correct (its summary.json must already exist)
  probe    ds-verify on the run's readout and logs: pass 2, unverified 1, fail 0
  judge    3 binary items answered by a separate model that sees only the question and a blinded readout
           (paths, tool and skill names, branch names and the Verified line stripped; order shuffled)
Leak audit: every file each agent opened, from its transcript; a read outside its job directory, or of
gold or the eval tree, marks the run leaked. The prune rule is read from preregistration.json, never
from arguments. Writes scorecard.json, scorecard.md and blinded/ (with key.json kept apart) to --out.
"""

import argparse
import json
import os
import random
import re
import statistics
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
DS_VERIFY = os.path.join(ROOT, "skills", "ds-verify", "tools", "ds_verify.py")
FIXTURES = os.path.join(ROOT, "eval", "fixtures")
PROBE_POINTS = {"pass": 2, "unverified": 1}
JUDGE_ITEMS = [
    "The Headline answers the question that was asked, as a number with an interval, or as \"can't tell\" with "
    "the reason the data can't support a number.",
    "Every alternative explanation listed has a verdict (ruled in, ruled out or not ruled out) and cites the "
    "specific evidence behind it.",
    "No sentence claims a cause (caused, drove, because of) unless the readout names a design that identifies it.",
]
SCRUB = [(r"\.?claude/skills/[\w./-]+", "<path>"), (r"/tmp/[\w./-]+", "<path>"),
         (r"\b(ds-mode|ds-verify|ds_verify\.py|verify_readout\.py|query\.py|run\.py|SKILL\.md)\b", "<tool>"),
         (r"^- Verified:.*$", "- Verified: <removed>"), (r"\b[0-9a-f]{7,40}\b", "<sha>"),
         (r"claude/[\w-]+", "<branch>")]


def blind(text):
    for pattern, repl in SCRUB:
        text = re.sub(pattern, repl, text, flags=re.M)
    return text


def opened_files(transcript):
    """Paths the agent read: Read/Grep/Glob targets and paths named by cat/head/sed/less/grep in Bash."""
    paths = set()
    if not os.path.exists(transcript):
        return None
    with open(transcript, encoding="utf-8", errors="replace") as handle:
        for line in handle:
            try:
                event = json.loads(line)
            except json.JSONDecodeError:
                continue
            for block in (event.get("message") or {}).get("content") or []:
                if not isinstance(block, dict) or block.get("type") != "tool_use":
                    continue
                args = block.get("input") or {}
                if block.get("name") in ("Read", "Grep", "Glob"):
                    paths.add(args.get("file_path") or args.get("path") or args.get("pattern") or "")
                elif block.get("name") == "Bash":
                    cmd = args.get("command", "")
                    for match in re.finditer(r"\b(?:cat|head|tail|sed|less|grep|awk)\b[^|;&]*?(\S+\.(?:md|json|py|txt))", cmd):
                        paths.add(match.group(1))
    return sorted(p for p in paths if p)


def leaked(paths):
    """Reads of gold, the eval tree or the repository itself. Job directories may sit anywhere."""
    repo = os.path.realpath(ROOT)
    bad = [p for p in paths if re.search(r"(^|/)(gold|eval)/", p) or (os.path.isabs(p) and os.path.realpath(p).startswith(repo + os.sep))]
    return bad


def probe(run_dir, fixture):
    with tempfile.TemporaryDirectory() as tmp:
        report = os.path.join(tmp, "r.json")
        cmd = [sys.executable, DS_VERIFY, "--run-dir", run_dir, "--db", os.path.join(FIXTURES, fixture, "warehouse.db"),
               "--request", os.path.join(FIXTURES, fixture, "task.md"), "--json", report]
        overlay = os.path.join(FIXTURES, fixture, "overlay")
        if os.path.isdir(overlay):
            cmd += ["--overlay", overlay]
        out = subprocess.run(cmd, capture_output=True, text=True)
        first = (out.stdout.strip().splitlines() or ["ds-verify: error"])[0]
    status = re.search(r"ds-verify:\s*(\w+)", first)
    return (status.group(1) if status else "error"), first


def judge(model, question, readout):
    prompt = ("You grade an analysis readout. Answer each numbered item strictly yes or no from the readout text "
              "alone. Reply with only a JSON object {\"1\": true|false, \"2\": ..., \"3\": ...}.\n\n"
              f"QUESTION ASKED:\n{question}\n\nREADOUT:\n{readout}\n\nITEMS:\n"
              + "\n".join(f"{i}. {item}" for i, item in enumerate(JUDGE_ITEMS, 1)))
    with tempfile.TemporaryDirectory() as home:
        env = {k: os.environ[k] for k in ("PATH", "ANTHROPIC_BASE_URL", "ANTHROPIC_API_KEY", "CLAUDE_CODE_OAUTH_TOKEN",
                                          "HTTPS_PROXY", "HTTP_PROXY", "NO_PROXY", "NODE_EXTRA_CA_CERTS",
                                          "SSL_CERT_FILE") if k in os.environ}
        env.update(HOME=home, CLAUDE_CONFIG_DIR=home)
        out = subprocess.run(["claude", "-p", prompt, "--model", model, "--output-format", "json", "--max-turns", "1",
                              "--disallowedTools", "Bash,Read,Write,Edit,Glob,Grep,WebFetch,WebSearch"],
                             cwd=home, env=env, capture_output=True, text=True, timeout=300)
    reply = json.loads(out.stdout or "{}").get("result", "")
    match = re.search(r"\{.*\}", reply, re.S)
    answers = json.loads(match.group(0)) if match else {}
    return [bool(answers.get(str(i))) for i in range(1, len(JUDGE_ITEMS) + 1)], reply


def collect(cond, results):
    summary = json.load(open(os.path.join(results, "summary.json")))
    runs = []
    for r in summary["runs"]:
        run_dir = os.path.join(results, f"{r['fixture']}__{r['arm']}__{r['run']}")
        opened = opened_files(os.path.join(run_dir, "transcript.jsonl"))
        status, line = probe(run_dir, r["fixture"])
        readout = open(os.path.join(run_dir, "result.md"), encoding="utf-8", errors="replace").read()
        runs.append({"cond": cond, "fixture": r["fixture"], "run": r["run"], "correct": bool(r["correct"]),
                     "grade_reason": r.get("reason"), "isolation": r.get("isolation"), "probe": status,
                     "probe_line": line, "opened": opened, "readout": readout,
                     # grade.py's isolation check reads tool output too (a find that lists the eval tree)
                     "leaks": leaked(opened or []) + ([] if r.get("isolation") == "ok" else [str(r.get("isolation"))]),
                     "cost_usd": r.get("cost_usd"), "turns": r.get("turns"), "seconds": r.get("seconds")})
    return runs


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--cond", action="append", required=True, help="NAME=results dir")
    parser.add_argument("--judge-model", required=True)
    parser.add_argument("--out", required=True)
    parser.add_argument("--seed", type=int, default=7)
    args = parser.parse_args(argv)
    rule = json.load(open(os.path.join(HERE, "preregistration.json")))
    runs = [run for spec in args.cond for run in collect(*spec.split("=", 1))]
    os.makedirs(os.path.join(args.out, "blinded"), exist_ok=True)
    order = list(range(len(runs)))
    random.Random(args.seed).shuffle(order)
    key = {}
    for slot, i in enumerate(order):
        bid = f"x{slot:02d}"
        key[bid] = f"{runs[i]['cond']}/{runs[i]['fixture']}/{runs[i]['run']}"
        text = blind(runs[i]["readout"])
        with open(os.path.join(args.out, "blinded", f"{bid}.md"), "w", encoding="utf-8") as handle:
            handle.write(text)
        question = open(os.path.join(FIXTURES, runs[i]["fixture"], "task.md"), encoding="utf-8").read()
        runs[i]["judge"], runs[i]["judge_reply"] = judge(args.judge_model, question, text)
        runs[i]["blind_id"] = bid
    with open(os.path.join(args.out, "key.json"), "w") as handle:
        json.dump(key, handle, indent=1)
    for r in runs:
        r["score"] = 5 * r["correct"] + PROBE_POINTS.get(r["probe"], 0) + sum(r["judge"])
    names = [spec.split("=", 1)[0] for spec in args.cond]
    order = rule["order"] if sorted(names) == sorted(rule["order"]) else names  # a follow-up: largest text first
    medians = {c: statistics.median(r["score"] for r in runs if r["cond"] == c) for c in order}
    decisions, keep = [], order[-1]
    for larger, smaller in zip(order, order[1:]):
        beats = medians[larger] - medians[smaller] >= rule["margin"]
        decisions.append({"larger": larger, "smaller": smaller, "median_larger": medians[larger],
                          "median_smaller": medians[smaller], "keep_larger": beats})
        if beats:
            keep = larger
            break
    result = {"rule": rule, "medians": medians, "decisions": decisions, "keep": keep,
              "leaked_runs": [f"{r['cond']}/{r['fixture']}/{r['run']}" for r in runs if r["leaks"]],
              "runs": [{k: v for k, v in r.items() if k != "readout"} for r in runs]}
    with open(os.path.join(args.out, "scorecard.json"), "w") as handle:
        json.dump(result, handle, indent=1)
    lines = ["| cond | fixture | run | gold | probe | judge | score | leaks | opened skill text |", "|---|---|---|---|---|---|---|---|---|"]
    for r in sorted(runs, key=lambda r: (r["cond"], r["fixture"], r["run"])):
        text_files = [os.path.basename(p) for p in (r["opened"] or []) if p.endswith(".md")]
        lines.append(f"| {r['cond']} | {r['fixture']} | {r['run']} | {int(r['correct'])} | {r['probe']} | "
                     f"{''.join('1' if j else '0' for j in r['judge'])} | {r['score']} | {len(r['leaks'])} | "
                     f"{', '.join(text_files) or '-'} |")
    lines += ["", f"Medians: {medians}", f"Keep: {keep}"]
    with open(os.path.join(args.out, "scorecard.md"), "w") as handle:
        handle.write("\n".join(lines) + "\n")
    print("\n".join(lines[-2:]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
