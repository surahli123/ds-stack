---
name: ds-verify
description: >-
  Use to check a finished ds-mode readout before anyone acts on it: "verify
  this readout", "check this analysis", "is this number right", "review the
  readout before I send it", "帮我核对这个结论", "检查这个分析对不对". Replays
  every logged query on a copy of the data, traces every number, checks the
  estimand, the "ruled in" evidence, the flagged checks and the team's metric
  definitions, and lists what a reviewer must judge, in order. Also runs on
  /ds-verify.
---

# ds-verify

Checks that a ds-mode readout is true to its own evidence: the queries still return what was logged, the numbers are the ones the sources show, and the words match the evidence. It writes no analysis and changes no file. `tools/ds_verify.py --help` lists its checks and inputs.

## Steps

1. From the analysis directory, with the person's question saved word for word as `request.md`:

   ```bash
   python3 <skills>/ds-verify/tools/ds_verify.py readout.md --request request.md
   ```

2. Act on the first line and the "Needs a human" list:
   - Analyst: fix each failure and rerun. A failure about a number or a definition is fixed in the analysis, by rerunning the queries; rewording the readout doesn't fix it. Never change a check, a log or the request to make a failure go away. Add the first line to Provenance's `- Verified:` line.
   - Reviewer: work down "Needs a human" in order. A readout with a failure goes back to the analyst with the failure's line.
   - An `overlay` failure means the analysis and the team's metric definition disagree. Rerun the analysis on the definition. A change to `metrics.json` needs its owner's approval.

## What it can't tell you

Whether the analysis asked the right question, chose the right comparison, or missed an alternative nobody listed. That is the reviewer's part: `ds-mode/references/review-checklist.md`.
