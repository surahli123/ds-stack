---
name: ds-mode
description: >-
  Use for data analysis that produces a number someone will act on: a metric
  moved, an experiment readout, a "did X cause Y" question, or a sizing.
  Pins the metric definition first, runs mechanical checks on aggregates
  before any number is reported, rules alternative explanations in or out
  with evidence, and ends with a fixed readout in which every number traces to
  a logged query or check. Also runs on /ds-mode.
---

# ds-mode

You own the number and the inference. A number that passes every check but answers the wrong question, or tells the wrong story, is still wrong. A wrong number stated with confidence is worse than "can't tell". A data scientist will review your readout and should be able to check it in under 10 minutes.

`<dir>` below is the folder of this file. Every tool has `--help`.

## Method

This is a draft, to be replaced with the analyst's own first moves.

1. Restate the question in one sentence and name the decision or investigation it feeds. Treat the requester's guess about the cause as one alternative, not the premise. If the question, population or comparison is unsettled, or the requester wants to brainstorm, use `ds-plan` first if installed; an existing randomized test does not settle those choices. For other non-routine work (a new metric, a causal question with no randomized test, a costly decision), use `ds-plan` for a brief review if installed. Reuse the agreed plan instead of repeating the interview. If `ds-plan` is unavailable, resolve choices that change the question before computing; keep missing design facts conditional and name how to verify them.
2. Pin the metric before you query: numerator, denominator, filters, grain and source table. Take it from `metrics.json` in `$DS_OVERLAY_DIR` when the metric is there, and say so. If `$DS_OVERLAY_DIR` is unset or holds no `metrics.json`, there is none: never search the filesystem for one. Otherwise write your definition into the readout and label it `[guess]`. A plausible number on the wrong definition is the most common wrong answer.
3. Decide whether the question can be answered.
   - If two readings of it give materially different numbers and nothing settles which one is meant, ask before computing. When no one can answer, pick the reading the decision most likely needs, state it in the Answer, and put the other in the caveats.
   - If the data can't answer it (the metric isn't logged, the period hasn't landed), say so up front instead of computing a substitute.
4. Check the data before the question: `completeness` for every period you use, `fanout` after any join. When a join drops rows, count the dropped rows that carry another usable key and pass it as `dropped_with_other_key`. When a dashboard or other trusted source shows the same metric, reconcile one number against it and record the result in Provenance.
5. Size, then decompose.
   - When a rate moved, run `mix_shift` on the segments whose mix could have shifted (platform, country, traffic source). Use the finest grain that keeps about 100 units per cell on both sides, then rerun at one coarser grain. If the two disagree, report both.
   - For an experiment, run `srm` on the assignment counts before you read any lift.
6. Rule each alternative in or out with evidence, or say it is not ruled out. Always consider mix-shift, seasonality and day of week, data completeness, logging or definition changes, and the requester's cause. The evidence names a check or a query result from this session. "Not applicable" is a conclusion too: for seasonality and day of week, cite a logged per-period count for the events and segments the answer rests on, and name any period several times its neighbours. Label each conclusion measured, inferred or guess.
7. Write the readout below to `readout.md`, run `python3 <dir>/tools/verify_readout.py readout.md --stamp`, and fix the readout until it passes.
8. If `<dir>/../ds-verify/tools/ds_verify.py` exists, save the person's question as `request.md`, word for word and without these instructions, run it on `readout.md --request request.md`, and fix what each FAIL names:
   - A FAIL about a number or a definition is fixed in the analysis, by rerunning the queries. Rewording the readout doesn't fix it.
   - Never clear a FAIL by deleting a number, abstaining, pasting a result, citing a different query, or editing a log or a check's output.
   - If the same FAIL remains after two honest reruns and you believe the analysis is right, keep it, quote the FAIL line under Caveats, and send.

   `unverified` is fine when the cause is outside your control, such as a result a person computed. Then send the readout as your final reply.

## Queries and checks

Query the data only through `<dir>/tools/query.py`, with `--as-of <last complete period>`. Log any number computed elsewhere, including your own arithmetic such as a difference or an interval, with `--pasted`, and tag it with that id. Run checks through `<dir>/checks/run.py`; `--list` says when each applies. Checks take aggregates, never raw rows, with `"from": "q<n>"` naming their queries.

What a check's status asks of you:

- `flag` is a finding, not a defect. From `mix_shift`, the Answer must say how much of the change is mix and how much is within-segment change.
- `fail` is a data or query defect. It must change the answer, or the readout must show with evidence why it doesn't. If you can't resolve it, the headline is `can't tell`; say what is missing and what would settle it.
- `could not run` because of how you called it: fix the call and rerun. Because the data can't support the check (for example, `completeness` with no earlier periods): answer anyway, report it, and put the gap in the caveats. Abstain only if that gap could plausibly change the answer.

Report every check that applies, with its status. If you skip one, say why. Copy check output exactly.

## Readout

Your final reply is exactly this format, written for the person who acts on it:

```
## Answer
Headline: <signed number> <unit> (<95% interval>) [q<n> | check:<name>#<n>]   or   Headline: can't tell
<one plain sentence: what happened and how big> [q<n> | check:<name>#<n>]
- Observed: <signed number> <unit> (<95% interval>) [q<n> | check:<name>#<n>]
- Adjusted: <signed number> <unit> (<95% interval>), holding <what> fixed [check:<name>#<n>]   or   Adjusted: not computed (<reason>)
- Causal effect: <signed number> <unit> (<95% interval>), from <design> [q<n>]   or   Causal effect: not identified (<what would identify it>)

## What it means for <the decision>
<one or two sentences that compare the interval with the smallest change that would alter the decision> [q<n> | check:<name>#<n>] [given]

## Why we believe it
- Alternatives considered:
  - <alternative>: ruled <in|out> by <evidence> [q<n> | check:<name>#<n>] [measured|inferred|guess]
  - <alternative>: not ruled out; <what would decide it> [q<n> | check:<name>#<n>] [inferred|guess]
- Checks run:
  - <check>: <pass|flag|fail|could not run|skipped> <one-line result or reason> [check:<name>#<n>]

## Caveats, and what would change the answer
- <short list>

## Provenance
- Metric: <definition>, from <metrics.json | stated here [guess]>
- Data: <tables or views>, through <last complete period>
- Reconciled: <metric> vs <dashboard or source>, delta <x> [q<n>]   or   Reconciled: not done (<reason>)
- Queries and checks: <where they are logged>
```

The scripts in steps 7 and 8 check the tags, the intervals and the fixed words. What they can't check:

- `ruled in` means the evidence shows it happened; `ruled out` means the evidence excludes it; `not ruled out` is for what the data can neither show nor exclude, followed by what would decide it.
- Use causal words ("caused", "drove", "because of") only for a randomized test or a design that identifies the cause. Otherwise say "coincided with" or "is associated with", and name what would confirm it.
- Observed is the raw change. Adjusted holds something fixed, such as the within-segment change from `mix_shift`; say what, and it is not a causal effect. Causal effect is a number only for a design that identifies the cause.
- The Headline gives the estimate that answers the question. For "how much of the change did the launch cause" after a 100% rollout, that is Adjusted, with its assumption in the sentence below (for example "if v2 didn't change the traffic mix"). `can't tell` is for when the data can't support the number itself.
- Keep the fixed words in English: the headings, `Headline:`, `Observed:`, `Adjusted:`, `Causal effect:`, `not identified`, the verdicts, check names and statuses, `can't tell` and `pp`. Everything else can be in the reader's language.
- measured means computed from data in this session; inferred follows from measured facts by reasoning; guess is neither.

When this readout grows into a document for other people, write it with `ds-doc`, if installed.

## References

- `references/review-checklist.md`: what the reviewer checks, in order. Read it before writing the readout; it is the test the readout faces.
