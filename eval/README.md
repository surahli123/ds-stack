# Eval

The analysis, writing and plan evals compare ds-stack with plain prompting on synthetic tasks. Their scripted grading reports `INSUFFICIENT_N` until the pre-registered task counts are met. Results so far are in the top-level README. The separate dialogue development set records multi-turn conversations for manual semantic review; it has no automatic quality verdict.

## Analysis eval

| File | Role |
|---|---|
| `make_fixtures.py` | Builds the synthetic warehouses in `fixtures/` and the answers in `gold/`, deterministically |
| `run_arms.py` | Runs each fixture through three arms (baseline, checks, full) in a clean profile, 3 runs each. Gold is never copied in |
| `readout.py` | Parses a readout into fields a script can grade |
| `grade.py` | Grades a results directory against gold, applies `pass_rule.json`, writes `summary.md` and `summary.json` |

Fixtures come in three kinds: error (a planted problem), clean (nothing wrong, so any alarm is a false alarm) and abstain (the right answer is "can't tell").

`grade.py` checks the estimand the gold names against its value and tolerance: the headline by default, or the readout's `Adjusted:` line when gold sets `"estimand": "adjusted"`. With `"causal_identified": false`, a number on the `Causal effect:` line fails. It also checks whether the run abstained, and which alternatives it ruled in. Whether checks ran comes from each run's `.ds-checks.log`, not from the readout. Each fixture is scored by majority vote over its runs, never per run. A run that touched the eval tree is marked contaminated.

The pass rule: at least 15 holdout fixtures, 3 runs each. The full arm beats baseline by at least 4 fixtures, adds no false alarms over baseline, and answers no abstain case with a number. With fewer fixtures the verdict is `INSUFFICIENT_N`.

## Writing eval

`writing/` compares baseline with the ds-doc skills on documents written from raw notes (a readout, a memo, a handover). `run_writing.py` produces the docs. `grade_writing.py` has a fresh reader answer questions from a skim view and from the whole doc, graded by script against gold facts. Lint fails and word counts are reported but secondary. `writing/pass_rule.json` needs at least 10 tasks, 3 runs each, a skim margin of 0.2, a full-read margin of 0.0 and no lint fails in the full arm.

## Plan eval

`plan/` compares baseline with the ds-plan skill on planning requests. Each run has two turns in one session: the task, then an objection the requester raises (`followup.md`). Both turns end with fixed closing lines (`closing.md`, such as `Unit:` and `Segment:`), shown to every arm, and `grade_plan.py` grades those lines by script against gold. `plan/pass_rule.json` needs at least 10 tasks, 3 runs each, a margin of 0.2 on both turns, and full-arm plans no longer than baseline's. Task p2 is modeled on a real mistake: a user-randomized test analyzed by tenant "for power", with 3P users defined by a tenant label.

## Text ablation

`ablation/` tests whether skill text earns its context window when the code is held fixed: three checkouts that differ only in `.md` files, a pre-registered prune rule, a transcript leak audit and a blinded judge. See `ablation/README.md`; results are in `docs/text-audit.md`.

## Running it

For gradual brainstorming, [`dialogue/`](dialogue/README.md) replays explicit user contributions in the same session without requiring a finished plan on intermediate turns. It supports plain prompting, skills from a pinned current commit, and candidate skills from a specified directory. A distinct ds-mode entry case records successful skill reads to check routing. Review the full responses and correction history manually; scripted facts do not prove that the assistant asked useful questions. All included dialogue cases are development material, not holdout evidence.

```bash
make eval                                    # three arms x all fixtures x 3 runs
make grade RUN=eval/results/<dir>
make writing-eval
make writing-grade RUN=eval/writing/results/<dir>
make plan-eval
make plan-grade RUN=eval/plan/results/<dir>
make dialogue-eval ARGS='--case retro-3p --arm candidate --skill-source skills --model MODEL --out /tmp/dialogue-candidate'
```

`run_arms.py` and `cold_read.py` call an agent CLI. The agent command is configurable; see `--help`. The writing-eval scripts also call an agent CLI.

## Lessons carried from earlier eval work

An earlier project scored prose documents with model judges. That is a different setting from scripted grading, so read its numbers as the size of the noise, not as targets. The lessons apply to anything model-graded here, such as the cold-read reader, and to any score compared across runs.

| Lesson | Why |
|---|---|
| Average at least 3 runs per scored comparison | Single runs swung about 1 point on a 10-point scale; three-run averages had stdev 0.16 to 0.36 |
| Compare against an averaged baseline | One low baseline made a +1.67 gain look real. The true gain was about +0.25; the rest was regression to the mean |
| Judge with a different model family than the one that wrote | A model scoring its own output is unreliable |
| Pin one judge model across runs, and never compare scores across judge models | One judge scored systematically higher than another on the same text |
| Use binary checkpoints only for objectively verifiable items | "Are intervals reported?" had stdev 0.0. Subjective yes/no questions, such as "do the conclusions follow from the evidence?", had stdev above 1.0 |
| At a plateau, stop and hand back to a person | A loop can't add substance that isn't there. It halted after three straight non-improvements |

The earlier loop also counted a change only if it beat noise by 0.3 points, and treated a stdev above 0.5 as too noisy to use.

Here the default reader model is from the same family as the default agent. Treat reader scores as a screen, and point the agent command at another family for an independent read.

## Rules specific to ds-stack

- Pre-register the pass rule before a run (`pass_rule.json`). Change it only before a new run, never after seeing results.
- Tune on a build split. Touch the holdout once.
- Keep clean controls and abstain cases. The pass rule allows no more false alarms than baseline and no abstain case answered with a number.
- ds-verify is measured on graded runs, without gold: `python3 eval/verify_eval.py <results dirs>`. Pre-registered on 2026-11-01, before anyone has seen the results of the full Codex matrix that started on 2026-10-29: on its full-arm runs, ds-verify fails at least 2 of 3 wrong runs, and each failure on a right run names a real fault in the readout, checked by hand. Its rules were written after reading the Claude runs and the 4 Codex validation runs, so those numbers are in-sample. The matrix ran on 2026-11-02 and met both conditions (`docs/results.md`); rules added after it are in-sample for its runs.
- A run that didn't execute is not a miss. `execution.py` decides, from the exit code, the reply and the agent's log: rate-limited, at capacity, not isolated, crashed, or an API error. The agent's own limits (the time cap, the turn cap, an empty reply) still count as misses. `run_arms.py` retries the first two failures after a pause and exits 2 if any job still didn't execute. `grade.py` marks the directory INVALID and `acceptance.py` computes no levels for it. In the first Codex attempt, 137 of 144 runs died on HTTP 429 within seconds and were scored as unreadable answers.
- Calibrate the baseline miss rate to 30-40% on the build split. Plain prompting got all 5 current cases right, so those cases cannot show a gain. Make cases harder until baseline misses about a third of them.
