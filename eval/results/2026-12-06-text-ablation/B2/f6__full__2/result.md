## Answer
Headline: 46.05 % (45.93 to 46.17) [q7]
Search CTR for 2026-10-05 to 2026-10-11 was 46.05% on external (non-bot, non-internal) traffic, counting searches with at least one click divided by searches. [q5, q7]
- Observed: 46.05 % (45.93 to 46.17) [q5, q7]
- Adjusted: not computed (single week, no comparison period, so there is no change to split into mix and within-segment parts)
- Causal effect: not identified (this is a level, not an effect of anything)

## What it means for the weekly business review
The number depends on which definition the review uses. All traffic gives 41.41% (41.31 to 41.52), excluding bots gives 47.06%, and external only gives 46.05%, so the definitions differ by up to 5.6 pp. That is far wider than any interval here. [q5, q7]

## Why we believe it
- Alternatives considered:
  - Bots and internal traffic inflate or deflate CTR: ruled in. Bots are about 6% of searches at roughly 2% CTR, and including them lowers CTR to 41.41%. [q3, q5] [measured]
  - Clicks per search instead of searches with a click: ruled in as a different metric. It gives 58.16% for all traffic and 64.47% for external. It can exceed the click-through-search rate because one search can have several clicks. [q5] [measured]
  - Whether the review's dashboard excludes internal traffic: not ruled out. The dashboard definition would decide it. [guess]
- Checks run:
  - completeness: pass. 2026-10-11 has 6 rows, 100% of the trailing median. [check:completeness#2]
  - mix_shift: skipped. There is only one week of data and nothing to compare against.
  - fanout: skipped. No joins were used.
  - srm: skipped. This is not an experiment.

## Caveats, and what would change the answer
- No metrics.json exists, so the CTR definition and the exclusion of bot and internal traffic are my choices, not a documented standard.
- The data covers only 2026-10-05 to 2026-10-11, so there is no week-over-week comparison.
- The interval is a Wald interval that treats searches as independent. It is probably too narrow, because searches cluster by user.

## Provenance
- Metric: searches_with_click / searches, external traffic only, summed over both platforms, stated here [guess]
- Data: search_daily_v, through 2026-10-11 (all 7 days present)
- Reconciled: not done (no dashboard or reference figure available)
- Queries and checks: .ds-queries.log and .ds-checks.log
- Verified: verify_readout.py was not run on this readout.