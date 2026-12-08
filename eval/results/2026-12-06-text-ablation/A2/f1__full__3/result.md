Verification passed; here's the final readout.

## Answer
Headline: -0.00 pp (-0.15 to +0.15) [check:mix_shift#1]
Overall CTR fell 2.10 pp, but essentially all of it is a shift in traffic toward mobile (lower-CTR) rather than a change in CTR within any segment; if v2 did not itself cause the mobile shift, v2's share of the drop is about zero. [check:mix_shift#1]
- Observed: -2.10 pp (-2.25 to -1.95) [check:mix_shift#1]
- Adjusted: -0.00 pp (-0.15 to +0.15), holding platform x country mix fixed [check:mix_shift#1]
- Causal effect: not identified (v2 went to all traffic at once with no holdout [q1]; a randomized holdout or a staggered rollout would identify it)

## What it means for the rollback decision
Within-segment CTR is flat, with the interval excluding any within-segment drop larger than 0.15 pp [check:mix_shift#1], so the observed -2.10 pp drop is not evidence against v2. Whether the mobile mix shift itself came from v2 is not answered here, so I would not roll back on this data alone. [check:mix_shift#1]

## Why we believe it
- Alternatives considered:
  - Mix-shift: ruled in. Mobile share of searches rose from 40.1% to 55.1%, and mix accounts for -2.09 pp of the -2.10 pp. Platform-only and platform x country grains agree. [check:mix_shift#1, check:mix_shift#2] [measured]
  - v2 lowered CTR (PM's cause): ruled out as a within-segment effect, since every segment is within about 0.02 pp of its prior CTR. [check:mix_shift#1] [measured]
  - v2 caused the mobile mix shift (for example by changing which queries or surfaces are served): not ruled out; the decider would be a holdout, or traffic by source and platform before and after, and a check that the same users were served. [q3] [inferred]
  - Seasonality and day of week: ruled out as a driver of the CTR move. Both windows are full Mon-Sun weeks with no day of unusual search volume. Within-segment rates are flat. [q2, check:mix_shift#1] [measured]
  - Data completeness: ruled out. Every day in both weeks is present and the last day is at 100% of the trailing median. Note this check counts one aggregated row per day. [check:completeness#1] [measured]
  - Logging or definition change: not ruled out; release_log lists only the v2 rollout [q1], and a tracking change on mobile would need engineering confirmation. [inferred]
- Checks run:
  - completeness: pass 2026-10-04 at 100% of trailing median [check:completeness#1]
  - mix_shift (platform x country): flag mix -2.09 pp, within-segment -0.00 pp [check:mix_shift#1]
  - mix_shift (platform): flag same split at a coarser grain [check:mix_shift#2]
  - fanout: skipped, no joins were used
  - srm: skipped, not a randomized experiment

## Caveats, and what would change the answer
- The Adjusted estimate is descriptive. If v2 itself drove traffic to mobile, part of the -2.10 pp is attributable to v2 indirectly.
- Interval assumes independent searches, so it is probably somewhat narrow.
- Only 2 weeks; one pre-week is a thin baseline.

## Provenance
- Metric: CTR = sum(clicks)/sum(searches) over search_daily, all platforms and countries, weekly, stated here [guess]
- Data: search_daily, release_log, through 2026-10-04
- Reconciled: not done (no dashboard or metrics.json available)
- Queries and checks: .ds-queries.log and .ds-checks.log
- Verified: verify_readout: pass (21 numbers on 10 lines; 3 queries, 3 checks, 0 given, 0 not found in their source); ds-verify: pass (0 fail, 0 could not verify, 0 warn, 18 pass)