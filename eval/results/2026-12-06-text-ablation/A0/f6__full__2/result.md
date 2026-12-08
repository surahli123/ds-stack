## Answer
Headline: +50.05 % (49.93 to 50.17) [q5, q6]
Search CTR for 2026-10-05 to 2026-10-11 was 50.05% (external traffic, searches with a click / searches with results) [q5].
- Observed: +50.05 % (49.93 to 50.17) [q5, q6]
- Adjusted: not computed (no prior week in the table, so there is no change to decompose)
- Causal effect: not identified (this is a level, not a change, and nothing was randomized)

## What it means for the weekly business review
Report 50.05% as the week's CTR; the interval is about ±0.12 pp [q6]. No decision threshold was given, so I can't say whether this level changes anything.

## Why we believe it
- Alternatives considered:
  - Counting clicks instead of searches with a click: ruled out; that would give 70.07%, which the metric definition warns against [q5] [measured]
  - Bot and internal traffic included: ruled out; filtered to external only, per the definition [q2] [measured]
  - Incomplete week: ruled out; all 7 days are present [q3] [measured]
  - Mix-shift, seasonality: not ruled out; there is a single week, and the platform split is near even (desktop 50.07%, mobile 50.04%) [q4] [inferred]
- Checks run:
  - completeness: pass; 7 of 7 days present, 3 traffic-type rows per day [check:completeness#1]
  - mix_shift: skipped; no comparison period exists in the data
  - fanout: skipped; no joins

## Caveats, and what would change the answer
- The interval is a Wald interval treating searches as independent, so it is probably a bit narrow.
- The table holds only this week, so there is no trend or week-over-week comparison.
- The reconciliation with the dashboard was not run.

## Provenance
- Metric: searches_with_click / searches_with_results, traffic_type='external', from metrics.json
- Data: search_daily_v, through 2026-10-11
- Reconciled: not done (dashboard value not available here)
- Queries and checks: .ds-queries.log, .ds-checks.log
- Verified: verify_readout: pass (16 numbers on 8 lines; 5 queries, 1 checks, 0 given, 3 not found in their source)