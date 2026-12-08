## Answer
Headline: 50.05 % (49.93 to 50.18) [q6, q7]
Search CTR for 2026-10-05 to 2026-10-11 was 50.05%, using the official definition: external traffic, searches with a click ÷ searches with results. [q6]
- Observed: 50.05 % (49.93 to 50.18), level for the week; no prior week in the data, so no change is computed [q6, q7]
- Adjusted: not computed (no earlier period to compare, so there is no change to split into mix and within-segment parts)
- Causal effect: not identified (this is a level, not an intervention; there is no experiment or comparison period)

## What it means for the weekly business review
Report 50.05%. The definition matters more than sampling noise: dividing by all searches instead of searches with results gives 46.05% [q6].

## Why we believe it
- Alternatives considered:
  - Denominator is all searches rather than searches with results: ruled out by the owner's definition in metrics.json; using it would give 46.05% [q6] [measured]
  - Bots and internal traffic included: ruled out by the definition, which excludes them [measured]
  - Incomplete week: ruled out; 7 days loaded with 6 rows each [check:completeness#1] [measured]
- Checks run:
  - completeness: pass 7 days loaded, last day 100% of trailing median [check:completeness#1]
  - mix_shift: skipped, no comparison period
  - fanout: skipped, no joins

## Caveats, and what would change the answer
- Only this week is in the warehouse, so no week-over-week change or trend is possible.
- The interval is a simple binomial one on searches and ignores day-to-day clustering, so it is somewhat too narrow.
- I did not compare against the dashboard itself, only against the definition that was matched to it.

## Provenance
- Metric: searches_with_click ÷ searches_with_results, traffic_type = 'external', from metrics.json
- Data: search_daily_v, through 2026-10-11
- Reconciled: not done (the dashboard figure for this week isn't available here)
- Queries and checks: .ds-queries.log, .ds-checks.log
- Verified: verify_readout: pass (14 numbers on 7 lines; 2 queries, 1 checks, 0 given, 0 not found in their source); ds-verify: unverified (0 fail, 2 could not verify, 0 warn, 16 pass)