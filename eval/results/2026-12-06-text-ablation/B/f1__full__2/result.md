## Answer
Headline: -0.00 pp (-0.15 to +0.15 pp) [check:mix_shift#1]
Overall CTR fell 2.10 pp, from 30.42% to 28.32%. Almost all of that is a shift in traffic toward mobile, which has a lower CTR. Within each platform and country, CTR did not change. This holds if v2 itself didn't cause the traffic shift. [check:mix_shift#1]
- Observed: -2.10 pp (-2.25 to -1.95 pp) [check:mix_shift#1]
- Adjusted: -0.00 pp (-0.15 to +0.15 pp), holding platform×country mix fixed [check:mix_shift#1]
- Causal effect: not identified (v2 went to 100% of traffic with no holdout, so there is no concurrent control. A v1 holdout, or an A/B split by platform and country, would identify it.)

## What it means for the rollback decision
The drop is not evidence against v2 on a like-for-like basis. The within-segment effect is bounded at about ±0.15 pp, while the observed drop is 2.10 pp. Rolling back would recover almost none of the 2.10 pp, unless v2 itself caused the mobile share to rise (not ruled out). [check:mix_shift#1] [q3]

## Why we believe it
- Alternatives considered:
  - Mix shift to mobile: ruled in. Mobile share went from 40.1% to 55.1% of searches, and mix accounts for -2.09 pp of the -2.10 pp (99.9%). [check:mix_shift#1] [measured]
  - A within-segment ranking effect from v2: ruled out beyond about ±0.15 pp. Every segment's CTR is flat; for example desktop-US is 37.07% before and after. [check:mix_shift#1] [measured]
  - v2 causing the mix shift, for example by changing routing or the mobile experience: not ruled out. Mobile share jumped on exactly the rollout day, so the timing coincides. Traffic-source and routing logs, or a holdout, would decide it. [q2] [inferred]
  - Seasonality or other concurrent changes: not ruled out. There is only one week of history before the rollout and one release-log entry. [q1] [inferred]
- Checks run:
  - mix_shift: flag. Mix is 99.9% of the change; within-segment change is -0.00 pp (-0.15 to +0.15 pp). [check:mix_shift#1]
  - completeness: could not run. It needs at least 3 earlier periods and there are only 2 weeks. [check:completeness#1]
  - srm: skipped. There is no randomized assignment.
  - fanout: skipped. There were no joins.

## Caveats, and what would change the answer
- The interval assumes independent units, so daily autocorrelation could make it too narrow (the check reports `se_assumes_independent_units`).
- The comparison is one week against one week, with no pre-trend or day-of-week baseline.
- The "v2 didn't cause the mix shift" assumption is untested. If v2 caused it, for example by shifting traffic or users toward mobile, the drop would be partly attributable to v2 through that route.
- The within-segment bound only covers platform×country. Other unobserved mix could hide a v2 effect.

## Provenance
- Metric: CTR = clicks / searches, summed over the window, stated here [guess]. There is no metrics.json in the directory.
- Data: search_daily and release_log, through 2026-10-04.
- Reconciled: not done (no dashboard or source figure available to compare against).
- Queries and checks: .ds-queries.log (q1–q4) and .ds-checks.log (mix_shift#1, completeness#1), in the working directory.