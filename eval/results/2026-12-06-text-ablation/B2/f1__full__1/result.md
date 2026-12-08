## Answer
Headline: -0.00 pp (95% CI -0.15 to +0.15) [check:mix_shift#1]
Overall CTR fell 2.10 pp, from 30.42% to 28.32%. Essentially all of that is a shift in traffic toward mobile, which has a lower CTR. Within each platform CTR did not change. [q3, check:mix_shift#1]
- Observed: -2.10 pp (-2.25 to -1.95) [check:mix_shift#1]
- Adjusted: -0.00 pp (-0.15 to +0.15), holding platform mix fixed [check:mix_shift#1]
- Causal effect: not identified (v2 went to 100% of traffic with no holdout or randomized arm, so there is no concurrent control group)

## What it means for the rollback decision
The drop is mix, not within-platform ranking quality. Mix accounts for -2.09 pp of the -2.10 pp, and the within-platform change is bounded at ±0.15 pp [check:mix_shift#1]. Rolling back would not restore the CTR unless v2 is also what moved the mobile share, which this data can't show. I have no stated threshold for a harmful change, so I can only say that any v2 effect within platforms is small, at most about 0.15 pp. [given]

## Why we believe it
- Alternatives considered:
  - Platform mix shift (mobile share 40.1% → 55.1%): ruled in by the decomposition, which gives mix -2.09 pp of the total -2.10 pp (99.8%) [check:mix_shift#1] [measured]
  - v2 degraded ranking within platforms: ruled out at the 0.15 pp level. Desktop CTR went 36.05% → 36.01% and mobile 22.02% → 22.06% [check:mix_shift#1] [measured]
  - v2 itself changed the mobile/desktop mix (for example through routing, latency or UI): not ruled out. The timing coincides with the rollout, and a traffic-source change or v2's effect on engagement could both explain it. Release notes, acquisition and traffic-source data, or a holdout would decide it. [inferred]
  - Other concurrent changes: release_log lists only the v2 rollout on 2026-09-28 [q1] [measured]. Other causes can't be excluded. [guess]
- Checks run:
  - mix_shift: flag, mix-dominant (mix share 99.8%, within-segment change ≈ 0) [check:mix_shift#1]
  - completeness: could not run, because there are fewer than 3 earlier periods. Both weeks have 14 platform-day rows, as expected for 7 days × 2 platforms [q2] [check:completeness#1]
  - srm: skipped, because this is not a randomized experiment.

## Caveats, and what would change the answer
- The decomposition is descriptive. If v2 caused the mobile share to rise, then v2 would be indirectly responsible for the overall drop.
- Only platform was held fixed. Country is also in the table, but I didn't decompose by it.
- The interval assumes independent units, which is a simplification. Day-level correlation could widen it. [check:mix_shift#1]
- One week before and one week after is a short window, with no earlier history to check for seasonality.

## Provenance
- Metric: CTR = sum(clicks) / sum(searches) from search_daily. No metrics.json was present, so this definition is stated here [guess].
- Data: search_daily and release_log, through 2026-10-04
- Reconciled: not done (no dashboard figure was provided)
- Queries and checks: .ds-queries.log, .ds-checks.log
- Verified: not run (verify_readout.py was not run)