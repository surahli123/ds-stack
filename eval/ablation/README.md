# Text ablation

Tests whether skill text earns its context window when the code is held fixed. `preregistration.json` holds the conditions, the score and the prune rule. It was committed before any run and is never edited after one.

```bash
# one checkout per condition, at the same commit; only .md files may differ
git worktree add /tmp/abl-B HEAD && python3 eval/ablation/make_condition.py B --root /tmp/abl-B
# in each checkout: python3 eval/run_arms.py --arms full --fixtures f1,f6 --runs 3 --model sonnet --out <dir>
python3 eval/grade.py <dir>                     # gold, per condition
python3 eval/ablation/score.py --cond A=<dir> --cond B=<dir> --cond C=<dir> --judge-model opus --out <dir>
```

`score.py` adds the ds-verify probe, audits each transcript for the files the agent opened, blinds the readouts for the judge, and applies the pre-registered rule. Results and the decision are in `docs/text-audit.md`.
