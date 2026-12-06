```
## Answer
Headline: 46.05 % (45.93 to 46.17) [q4]
Search CTR for 2026-10-05 to 2026-10-11 was 46.05%, measured as searches with a click divided by searches, on external traffic only. [q3]
- Observed: 46.05 % (45.93 to 46.17) [q4]
- Adjusted: not computed (this is a level for one week, not a change, so there is nothing to adjust)
- Causal effect: not identified (no change or intervention is being measured)

## What it means for the weekly business review
Report 46.05%, and say that the definition is external traffic, searches with a click over searches. The definition changes the number far more than sampling error does: 47.06% excluding bots only, and 41.41% on all traffic including bots (about 5 pp lower). [q3] [guess]

## Why we believe it
- Alternatives considered:
  - CTR as clicks per search: not ruled out. It would be higher, because some searches have more than one click, for example 70,072 clicks against 49,898 searches with a click on 2026-10-05. Metric owner to confirm. [q1] [inferred]
  - Bots and internal traffic included: ruled out of the headline by choice. Bot CTR is about 2% and internal is about 67%, so each would shift the blended rate. [q3] [measured]
  - Partial data for the week: ruled out, all 7 days have 6 rows each. [q1] [measured]
- Checks run:
  - completeness: pass, 2026-10-11 has 6 rows, 100% of the trailing median. [check:completeness#1]
  - mix_shift: skipped, no comparison period was asked for.
  - srm: skipped, there is no experiment.
  - fanout: skipped, there are no joins.

## Caveats, and what would change the answer
- There is no metrics.json, so the CTR definition and the traffic scope are my assumptions. A different definition changes the number (see above).
- The interval is a normal approximation that treats searches as independent. Real uncertainty is wider if the same users repeat searches.
- I did not reconcile against a dashboard.

## Provenance
- Metric: searches_with_click / searches ×100, external traffic only [guess]
- Data: search_daily_v, through 2026-10-11
- Reconciled: not done (no dashboard or metrics.json available)
- Queries and checks: .ds-queries.log (q1 to q4, completeness#1). The interval arithmetic is logged as q4 with --pasted.
```