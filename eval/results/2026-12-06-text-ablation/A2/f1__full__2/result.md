## Answer
Headline: -0.00 pp (-0.15 to +0.15) [check:mix_shift#1]
Overall CTR fell 2.10 pp (30.42% to 28.32%), but essentially all of it is a shift in traffic toward mobile, which has a lower CTR. Within-platform/country CTR did not change, so v2's own effect is about zero if v2 did not itself cause the mobile shift. [check:mix_shift#1]
- Observed: -2.10 pp (-2.25 to -1.95) [check:mix_shift#1]
- Adjusted: -0.00 pp (-0.15 to +0.15), holding platform x country mix fixed [check:mix_shift#1]
- Causal effect: not identified (v2 went to all traffic at once with no holdout or concurrent control; a staggered or A/B rollout would identify it)

## What it means for the rollback decision
The within-segment effect interval (-0.15 to +0.15 pp) excludes a drop anywhere near the 2.1 pp observed, so the observed drop is not evidence against v2. The open question is why mobile share rose from 40.1% to 55.1%. [check:mix_shift#2, check:mix_shift#1]

## Why we believe it
- Alternatives considered:
  - Mix shift (platform, country): ruled in by a mix effect of -2.09 pp of the -2.10 pp total, with mobile weight going from 0.401 to 0.551. The coarse (platform) grain agrees. [check:mix_shift#1, check:mix_shift#2] [measured]
  - v2 lowered CTR (PM's view): not ruled out as a cause of the mix shift (for example, v2 changing what traffic arrives or how mobile is logged). Within-segment CTR is flat. [check:mix_shift#1] [inferred]
  - Day of week / seasonality: ruled out as a driver of the mix shift. Both windows are Mon-Sun, and no day is out of line in daily search volume. [q2] [inferred]
  - Logging/definition change coinciding with launch: not ruled out. release_log lists only the v2 rollout, and nothing else could be checked. [q1] [inferred]
  - Data completeness: ruled out, since all 14 days are present in both weeks. [q2] [measured]
- Checks run:
  - mix_shift (platform x country grain): flag, mix explains ~100% [check:mix_shift#1]
  - mix_shift (platform grain): flag, same result [check:mix_shift#2]
  - completeness: could not run, under 3 earlier periods [check:completeness#1]
  - fanout: skipped, no joins
  - srm: skipped, not a randomized test

## Caveats, and what would change the answer
- Intervals assume independent searches. Clustering by day would widen them.
- Only two platforms and two country buckets were examined. Other hidden mix, such as traffic source, was not.
- The mobile share jump on rollout day is unexplained. If v2 caused it, v2 would be indirectly responsible for the drop.
- There is only one prior week, so no pre-trend.

## Provenance
- Metric: CTR = sum(clicks)/sum(searches) from search_daily, all rankers, daily grain [guess]
- Data: search_daily, release_log, through 2026-10-04
- Reconciled: not done (no dashboard or metrics.json available)
- Queries and checks: .ds-queries.log and .ds-checks.log
- Verified: verify_readout: pass (24 numbers on 9 lines; 2 queries, 3 checks, 0 given, 0 not found in their source); ds-verify: pass (0 fail, 0 could not verify, 2 warn, 15 pass)