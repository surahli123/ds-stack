## Answer
Headline: -0.00 pp (-0.15 to +0.15) [check:mix_shift#2]
Overall CTR fell 2.10 pp (30.42% to 28.32%), but almost all of that is a shift in traffic toward mobile, which has a lower CTR. Within desktop and within mobile, CTR did not change. [check:mix_shift#2]
- Observed: -2.10 pp (-2.25 to -1.95) [check:mix_shift#2]
- Adjusted: -0.00 pp (-0.15 to +0.15), holding platform mix fixed (mix effect -2.09 pp) [check:mix_shift#2]
- Causal effect: not identified (v2 went to all traffic at once with no holdout, so v1 and v2 never ran side by side in the same days; a holdout or staggered rollout would identify it)

## What it means for the rollback decision
The within-platform CTR change is within ±0.15 pp, so there is no sign v2 lowered CTR on either platform. The 2.1 pp drop is not evidence against v2 [check:mix_shift#2]. Mobile's share of searches rose from 40% to 55% [q4]. The data doesn't say why. It can't separate a v2 effect on platform mix from an outside traffic shift.

## Why we believe it
- Alternatives considered:
  - Platform mix shift: ruled in. It accounts for 100% of the drop, and mobile's share of searches rose from 40.1% to 55.1% [check:mix_shift#2] [measured]
  - v2 lowered CTR within a segment: ruled out at platform and platform×country grain. The platform-grain effect is -0.00 pp (-0.15 to +0.15) [check:mix_shift#1, check:mix_shift#2] [measured]
  - v2 caused the mobile traffic increase: not ruled out. A holdout or the traffic-source and marketing calendar would decide it [inferred]
  - Incomplete data: ruled out. All 14 days have 4 rows each [check:completeness#2] [measured]
  - Day of week and seasonality: not ruled out beyond comparing two full 7-day weeks. Rows per day are stable at 4 [q2] [inferred]
- Checks run:
  - mix_shift (platform×country): flag, mix-dominant [check:mix_shift#1]
  - mix_shift (platform): flag, mix-dominant [check:mix_shift#2]
  - completeness: pass for 2026-10-04 [check:completeness#2]. My first run (completeness#1) failed because I left the last days out of the spec, so I reran it with all 14 days.
  - fanout: skipped, no joins
  - srm: skipped, not a randomized test

## Caveats, and what would change the answer
- The intervals assume independent searches, so the real ones are somewhat wider.
- v1 and v2 cover disjoint dates, so v2's within-platform effect comes from a before/after comparison, not a controlled one.
- If v2 caused the mobile share to rise (for example through changed entry points), v2 would be indirectly responsible for the drop.
- There are only two weeks of data.

## Provenance
- Metric: CTR = sum(clicks)/sum(searches) over search_daily, pooled across rows [guess]
- Data: search_daily, release_log, through 2026-10-04
- Reconciled: not done (no dashboard available)
- Queries and checks: .ds-queries.log and .ds-checks.log
- Verified: verify_readout: pass (27 numbers on 9 lines; 2 queries, 3 checks, 0 given, 1 not found in their source); ds-verify: pass (0 fail, 0 could not verify, 1 warn, 18 pass)