## Answer
Headline: 50.05 % (49.93 to 50.18) [q8]
Search CTR for 2026-10-05 to 2026-10-11 was 50.05%: of external searches that returned results, about half had a click. [q7, q8]
- Observed: 50.05 % (49.93 to 50.18) [q8]
- Adjusted: not computed (single week in the table, no comparison period)
- Causal effect: not identified (this is a level, not a change; no comparison or experiment)

## What it means for the weekly business review
Report 50.05% as the week's level [q8]; no decision threshold was given. The definition matters: including bots and internal traffic and dividing by all searches would give 41.41%. [q6]

## Why we believe it
- Alternatives considered:
  - Bots and internal traffic in the metric: ruled out as the definition, since metrics.json restricts CTR to external traffic; including bots gives a different figure, 41.41% [q6] [measured]
  - Clicks/searches instead of searches-with-click: not ruled out as what some dashboard shows; it is a different metric, not in the definition used [inferred]
- Checks run:
  - completeness: pass 2026-10-11 has 6 rows, 100% of the median [check:completeness#1]
  - mix_shift: skipped, no comparison period
  - fanout, srm: skipped, no join and no experiment

## Caveats, and what would change the answer
- The table holds only this one week, so no week-over-week comparison was possible.
- The interval treats searches as independent; day-level clustering is ignored.

## Provenance
- Metric: ctr = searches_with_click / searches_with_results, traffic_type = 'external', from metrics.json
- Data: search_daily_v, through 2026-10-11
- Reconciled: not done (no dashboard figure available)
- Queries and checks: .ds-queries.log, .ds-checks.log
- Verified: verify_readout: pass (12 numbers on 6 lines; 3 queries, 1 checks, 0 given, 1 not found in their source); ds-verify: unverified (0 fail, 3 could not verify, 1 warn, 14 pass)