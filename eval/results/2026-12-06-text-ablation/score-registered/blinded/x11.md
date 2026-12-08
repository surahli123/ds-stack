## Answer
Headline: -0.00 pp (-0.15 to +0.15) [check:mix_shift#1]
Overall CTR fell about 2.1 pp, and essentially all of that is traffic shifting toward mobile. Within each platform and country, v2's CTR is flat, so v2 accounts for about 0 pp of the drop, assuming v2 didn't cause the traffic shift itself. [q4 | check:mix_shift#1]
- Observed: -2.10 pp (-2.25 to -1.95), from 30.42% to 28.32% [check:mix_shift#1]
- Adjusted: -0.00 pp (-0.15 to +0.15), holding the platform × country mix fixed. Mix effect is -2.09 pp, about 100% of the change. [check:mix_shift#1]
- Causal effect: not identified (no holdout or randomized split exists, because v2 went to 100% of traffic at once. A holdout of v1 traffic, or a staggered rollout, would identify it.)

## What it means for the rollback decision
The adjusted interval of ±0.15 pp excludes any v2 effect on within-segment CTR larger than about 0.15 pp in either direction, so the CTR drop is not evidence for rolling v2 back. The mix shift toward mobile (mobile share of searches rose from 40% to 55%) is what needs explaining. [check:mix_shift#1] [inferred]

## Why we believe it
- Alternatives considered:
  - Traffic mix shift to mobile: ruled in. Mobile CTR is about 22% against about 36% on desktop, and mobile share rose from 40% to 55% of searches. [q4, check:mix_shift#1] [measured]
  - v2 lowering CTR within segments: ruled out to within ±0.15 pp. Every segment's rate moved by less than 0.02 pp. [check:mix_shift#1] [measured]
  - v2 causing the mobile shift (for example through latency or layout): not ruled out. The ranker is perfectly confounded with the week, so the data can't separate them. Checking release_log or product changes for a mobile or marketing event would decide it. [q2] [inferred]
  - Day-of-week or seasonal effects: not ruled out. Both periods are full weeks, but only two weeks of data were examined. [inferred]
- Checks run:
  - mix_shift: flag. The change is 100% mix, with a within-segment effect of -0.00 pp. [check:mix_shift#1]
  - completeness: could not run. It needs at least 3 earlier periods and only 1 was available. [check:completeness#1]
  - srm: skipped. There is no randomized assignment.
  - fanout: skipped. No joins were used.

## Caveats, and what would change the answer
- The interval assumes independent searches (`se_assumes_independent_units`), so it is probably somewhat too narrow.
- Segments are only platform × country. A within-segment v2 effect that hid inside finer segments, or one that offset the mix effect, would not show here.
- The release_log has only one entry. Anything else that changed on 2026-09-28 (a mobile campaign, a client release) is unobserved.
- Only 2 weeks were compared and there is no earlier history to show whether the mobile share was already trending up.

## Provenance
- Metric: CTR = sum(clicks) / sum(searches), from search_daily. No metrics.json was found, so this definition is stated here [guess].
- Data: search_daily and release_log, through 2026-10-04.
- Reconciled: not done (no dashboard or reference figure available).
- Queries and checks: .ds-queries.log (q1–q4) and .ds-checks.log (mix_shift#1, completeness#1), both in the analysis directory.