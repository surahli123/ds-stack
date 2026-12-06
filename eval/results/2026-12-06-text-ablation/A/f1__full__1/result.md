## Answer
Headline: -0.00 pp (-0.15 to +0.15 pp) [check:mix_shift#1]
CTR fell 2.10 pp week over week, but essentially all of it is a shift in traffic toward mobile (lower-CTR) searches, not lower CTR within any platform/country segment; this reading holds if v2 itself did not cause the mix shift [check:mix_shift#1].
- Observed: -2.10 pp (-2.25 to -1.95 pp) [check:mix_shift#1]
- Adjusted: -0.00 pp (-0.15 to +0.15 pp), holding platform x country mix fixed [check:mix_shift#1]
- Causal effect: not identified (v2 went to 100% on 2026-09-28 with no holdout; a holdout or staggered rollout, or a v1-vs-v2 split within the same days, would identify it) [q1]

## What it means for the rollback decision
Within-segment CTR change is -0.00 pp, and the interval (-0.15 to +0.15 pp) excludes any within-segment loss larger than about 0.15 pp, so the data give no reason to roll back v2 on CTR grounds; the 2.10 pp drop is mix (-2.09 pp) [check:mix_shift#1]. A rollback would not be expected to restore the drop unless v2 caused the mobile shift, which this data can't show.

## Why we believe it
- Alternatives considered:
  - Mix-shift: ruled in; mobile share of searches rose from 40.1% to 55.1%, mix effect -2.09 pp of -2.10 pp, and a coarser platform-only grain agrees (-2.09 pp mix) [check:mix_shift#1] [check:mix_shift#2] [measured]
  - v2 lowered CTR within segments: ruled out to within about 0.15 pp; each segment's CTR is unchanged (e.g. desktop-US 37.07% before and after) [check:mix_shift#1] [measured]
  - v2 caused the shift to mobile (e.g. changed which searches get logged or routed): not ruled out; needs a holdout, or traffic-source/platform logging data from before and after the rollout [inferred]
  - Data completeness: ruled out; all 4 segment rows present every day, latest day 100% of baseline [check:completeness#1] [q2] [measured]
  - Seasonality and day of week: ruled out for the week-over-week comparison; both windows are 7 full days, Monday to Sunday, with daily searches 96,377 to 103,253 and no outlier day [q2] [measured]. The mobile shift is a step on 2026-09-28 (daily CTR ~0.30 before, ~0.28 after) [q2] [measured]. Why the step happened is not explained [inferred]
  - Logging or definition change: not ruled out; release_log lists only the v2 rollout, and nothing else was found in it [q1] [inferred]
- Checks run:
  - mix_shift (platform x country): flag, mix-dominant; within-segment -0.00 pp, mix -2.09 pp [check:mix_shift#1]
  - mix_shift (platform only): flag, same conclusion [check:mix_shift#2]
  - completeness: pass, 4 rows on 2026-10-04 = 100% of baseline [check:completeness#1]
  - srm: skipped, not a randomized experiment
  - fanout: skipped, no joins

## Caveats, and what would change the answer
- Before/after with no control: anything else that changed on 2026-09-28 (campaign, app release, traffic source) would be mixed in; a holdout would settle it.
- The mix shift coincided with the v2 rollout; if v2 caused it, the effect of v2 on CTR is the full -2.10 pp. Platform-level traffic logs would settle it.
- Interval assumes independent searches (the check says so), so it is probably somewhat too narrow.
- Only one week on each side.

## Provenance
- Metric: CTR = sum(clicks) / sum(searches) over search_daily, all platforms and countries, stated here [guess]
- Data: search_daily, release_log, through 2026-10-04
- Reconciled: not done (no dashboard or metrics.json available)
- Queries and checks: .ds-queries.log (q1-q5), .ds-checks.log (mix_shift#1, mix_shift#2, completeness#1)
- Verified: verify_readout: pass (35 numbers on 12 lines; 2 queries, 3 checks, 0 given, 0 not found in their source)