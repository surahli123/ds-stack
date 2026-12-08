## Answer
Headline: -0.00 pp (-0.15 to +0.15) [check:mix_shift#1]
Overall CTR fell 2.10 pp, but essentially all of it is a shift in traffic toward mobile (lower-CTR) searches. Within each platform×country segment CTR did not change, so v2 has no detectable CTR effect on a like-for-like basis. [check:mix_shift#1]
- Observed: -2.10 pp (-2.25 to -1.95) [check:mix_shift#1]
- Adjusted: -0.00 pp (-0.15 to +0.15), holding platform×country mix fixed [check:mix_shift#1]
- Causal effect: not identified (v2 went to 100% of traffic at once with no holdout or concurrent control; the mobile mix shift began the same day, so it cannot be separated from v2 by design) [q2]

## What it means for the rollback decision
The drop is not explained by within-segment ranker quality. The like-for-like change is within ±0.15 pp [check:mix_shift#1], so v2 is not shown to hurt CTR, and rolling back would not be expected to recover the 2.10 pp [check:mix_shift#1]. The open question is why mobile share rose, and whether v2 itself caused that.

## Why we believe it
- Alternatives considered:
  - Mix-shift: ruled in. Mobile share of searches went from 40.1% to 55.1% while per-platform CTR was flat (desktop 36.05%→36.01%, mobile 22.02%→22.06%) [check:mix_shift#2] [measured]
  - v2 lowered CTR within segments: ruled out at the ±0.15 pp level, since within-segment change is -0.00 pp (-0.15 to +0.15) [check:mix_shift#1] [measured]
  - v2 caused the mobile mix shift (e.g. via changed query/traffic routing or UI): not ruled out; the daily series shows mobile jumping on 2026-09-28, the rollout day [q6]. What else shipped or ran that day (marketing, app release) and traffic-source data, which this table lacks, would settle it [inferred]
  - Seasonality/day of week: ruled out as the driver; both windows are Mon–Sun, daily search volume is stable (roughly 100k per day, no outlier day) [q5], and the platform split steps on 09-28 rather than drifting [q6] [measured]
  - Data completeness: ruled out; 4 rows per day on all 14 days [q5], latest day complete [check:completeness#2] [measured]
  - Logging or definition change: not ruled out; release_log has only the v2 rollout entry [q2], which cannot show tracking changes [inferred]
- Checks run:
  - mix_shift (platform×country): flag, mix explains ~100% of the change [check:mix_shift#1]
  - mix_shift (platform, coarser): flag, same result [check:mix_shift#2]
  - completeness: pass for 2026-10-04 on the corrected rerun [check:completeness#2]. The first call [check:completeness#1] failed ("no rows loaded") only because I left the target day's row count out of the spec.
  - srm: skipped, not an experiment
  - fanout: skipped, no joins

## Caveats, and what would change the answer
- The interval treats searches as independent units, so it is somewhat narrow [check:mix_shift#1].
- This is a two-week before/after comparison on a single-day full rollout. v2 could still have caused the mobile mix shift.
- Only platform and country were available as segments.

## Provenance
- Metric: CTR = sum(clicks)/sum(searches) over search_daily, weekly, stated here [guess]; no metrics.json available
- Data: search_daily, release_log, through 2026-10-04
- Reconciled: not done (no dashboard or other source provided)
- Queries and checks: .ds-queries.log and .ds-checks.log
- Verified: verify_readout: pass (29 numbers on 11 lines; 3 queries, 3 checks, 0 given, 0 not found in their source)
- Verified (ds-verify): ds-verify: pass (0 fail, 0 could not verify, 0 warn, 23 pass)