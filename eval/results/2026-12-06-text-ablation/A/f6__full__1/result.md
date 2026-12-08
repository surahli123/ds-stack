## Answer
Headline: +50.05 pp (95% interval 49.93 to 50.18) [q6]
Search CTR for 2026-10-05 to 2026-10-11 was 50.05% (321,780 searches with a click out of 642,880 searches with results, external traffic only). That is a level, not a change. [q4]
- Observed: +50.05 pp (95% interval 49.93 to 50.18) [q6]
- Adjusted: not computed (single-week level question, no comparison period in the data)
- Causal effect: not identified (no comparison or intervention; this is a level, not an effect)

## What it means for the weekly business review
Report CTR as 50.05%. No decision threshold was given, so I can't say whether this changes anything. [q6] [given]

## Why we believe it
- Alternatives considered:
  - Counting clicks instead of searches with a click: ruled out; that gives 70.07%, which is inflated by multi-click searches, and metrics.json says to use searches_with_click [q4] [measured]
  - Incomplete week: ruled out; all 7 days have both platform rows [q3] [measured]
  - Day of week / seasonality, mix shift: not ruled out; the table holds only this week for external traffic, so there is no prior week to compare against [q3] [inferred]
- Checks run:
  - completeness: pass 2026-10-11 has 2 rows, 100% of the trailing median [check:completeness#2]
  - mix_shift: skipped, no comparison period in the data and the question asks for a level
  - fanout: skipped, no joins
  - srm: skipped, not an experiment

## Caveats, and what would change the answer
- Not reconciled to the dashboard. If it differs by more than 0.1 pp, the definition or filter differs.
- The interval is binomial sampling only and treats searches as independent, so it is probably slightly narrow.
- A 50% CTR is high for search, but it is the value the metric definition gives.

## Provenance
- Metric: searches_with_click / searches_with_results, external traffic, from metrics.json
- Data: search_daily_v, through 2026-10-11
- Reconciled: not done (no dashboard value available here)
- Queries and checks: .ds-queries.log (q2 to q6), .ds-checks.log
- Verified: verify_readout: pass (14 numbers on 7 lines; 3 queries, 1 checks, 1 given, 0 not found in their source)