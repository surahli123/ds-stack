## Answer
Headline: -0.00 pp (-0.15 to +0.15 pp) [check:mix_shift#1]
Overall CTR fell 2.10 pp, but essentially all of it is a shift of traffic toward lower-CTR mobile; within each platform×country segment CTR did not change, if v2 didn't itself cause the mobile shift. [check:mix_shift#1]
- Observed: -2.10 pp (-2.25 to -1.95 pp) [check:mix_shift#1]
- Adjusted: -0.00 pp (-0.15 to +0.15 pp), holding platform×country mix fixed [check:mix_shift#1]
- Causal effect: not identified (v2 went to 100% with no holdout [q1]; a ranker-level holdout or randomized split would identify it)

## What it means for the rollback decision
The within-segment effect is bounded to about ±0.15 pp, so the data show no CTR harm from v2 on like-for-like traffic; the 2.10 pp drop is traffic mix, not a ranking regression, and is not a reason on its own to roll back. [check:mix_shift#1] [given]

## Why we believe it
- Alternatives considered:
  - Mix shift: ruled in; mobile share of searches rose from weight 0.401 to 0.551 while mobile CTR (0.2202) is far below desktop (0.3605); mix effect is -2.09 pp, 100% of the drop [check:mix_shift#1] [measured]
  - v2 lowered CTR within segments: ruled out at the ±0.15 pp level; within-segment effect is -0.00 pp (-0.15 to +0.15) [check:mix_shift#1] [measured]
  - Coarser grain (platform only) gives the same answer: mix -2.09 pp, within-segment -0.00 pp [check:mix_shift#2] [measured]
  - v2 caused the mobile traffic increase (e.g. via UI or routing): not ruled out; release_log has only the v2 entry, so check whether mobile volume rose for non-ranker reasons (campaign, app release, outage on desktop) [q1] [inferred]
  - Day of week or seasonality: ruled out as the driver; daily search volume is flat across both weeks (no day several times its neighbours), with a step in CTR on 2026-09-28 only [q2] [measured]
  - Data completeness: ruled out; 4 rows per day on every day [check:completeness#1] [measured]
- Checks run:
  - mix_shift (platform×country): flag mix-dominant, 100% mix [check:mix_shift#1]
  - mix_shift (platform): flag same result at the coarser grain [check:mix_shift#2]
  - completeness: pass 4 of 4 rows on 2026-10-04 [check:completeness#1]
  - srm: skipped, not an experiment; v2 was a full rollout with no assignment [q1]

## Caveats, and what would change the answer
- Ranker is perfectly confounded with time, so this is a before/after, not a causal estimate.
- If v2 itself shifted users to mobile, part of the mix effect would be v2's; the data can't separate this.
- Intervals assume independent searches (the check's own flag); real intervals are somewhat wider.
- Only 2 weeks and 4 segments; click-quality or downstream metrics were not examined.

## Provenance
- Metric: CTR = sum(clicks)/sum(searches) from search_daily, summed over days in each week [guess] (no metrics.json)
- Data: search_daily, release_log, through 2026-10-04
- Reconciled: not done (no dashboard or other source available)
- Queries and checks: .ds-queries.log (q1-q3), .ds-checks.log
- Verified: verify_readout: pass (29 numbers on 12 lines; 2 queries, 3 checks, 1 given, 4 not found in their source)