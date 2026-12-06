## Answer
Headline: -0.00 pp (-0.15 to +0.15) [check:mix_shift#1]
Overall CTR fell 2.10 pp, but essentially all of it is a shift toward mobile searches (low-CTR platform); within each platform CTR did not change, so the data show no sign v2 lowered CTR, if v2 didn't itself change the platform mix. [check:mix_shift#1]
- Observed: -2.10 pp (-2.25 to -1.95) [check:mix_shift#1]
- Adjusted: -0.00 pp (-0.15 to +0.15), holding platform mix fixed [check:mix_shift#1]
- Causal effect: not identified (no randomized holdout; v2 went to all traffic at once, so a v1 holdout or a pre/post with traffic mix known to be independent of v2 would identify it)

## What it means for the rollback decision
The within-platform interval (-0.15 to +0.15 pp) rules out a within-platform CTR loss larger than about 0.15 pp, so the 2.1 pp drop is not a reason to roll back. Whether v2 caused the mobile share to rise (40% to 55%) is not ruled out. [check:mix_shift#1] [q4]

## Why we believe it
- Alternatives considered:
  - Mix shift (mobile share 40.1% to 55.1%): ruled in; mix effect -2.09 pp of -2.10 pp [check:mix_shift#1] [measured]
  - v2 lowers CTR within platform: ruled out beyond about 0.15 pp; desktop 36.05% to 36.01%, mobile 22.02% to 22.06% [check:mix_shift#1] [q4] [measured]
  - Data completeness: ruled out; daily rows are stable and the last day is 102% of the trailing median [check:completeness#1] [q3] [measured]
  - Day of week/seasonality: ruled out for the daily totals; no day's search volume is far from its neighbours, and the CTR step is at 09-28 [q3] [measured]
  - Country mix: ruled out; US search volume is flat between weeks (385,317 vs 385,037) [q5] [measured]
  - v2 caused the traffic move to mobile (e.g. changed what users search or where): not ruled out; compare mobile share by day or channel before and after, and check for a mobile campaign or app release at the same time [inferred]
- Checks run:
  - mix_shift: flag; mix -2.09 pp, within-segment -0.00 pp [check:mix_shift#1]
  - completeness: pass; 2026-10-04 is in line with the trailing days [check:completeness#1]
  - srm: skipped; no randomized assignment exists
  - fanout: skipped; no joins

## Caveats, and what would change the answer
- Interval treats searches as independent, so it is probably too narrow (se_assumes_independent_units).
- Only two platforms and one coarse grain; country was not crossed with platform.
- Both weeks are short; no earlier history to check the trend.
- If v2 itself moved users to mobile, the observed drop would partly be its effect.

## Provenance
- Metric: CTR = sum(clicks)/sum(searches) from search_daily, stated here [guess]
- Data: search_daily, release_log, through 2026-10-04
- Reconciled: not done (no dashboard or metrics.json available)
- Queries and checks: .ds-queries.log (q1-q5), .ds-checks.log
- Verified: verify_readout: pass (32 numbers on 11 lines; 3 queries, 2 checks, 0 given, 0 not found in their source)