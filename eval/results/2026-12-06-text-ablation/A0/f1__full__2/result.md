## Answer
Headline: -0.00 pp (95% CI -0.15 to +0.15) [check:mix_shift#1]
Overall CTR fell 2.10 pp, but essentially all of it is a shift in traffic toward lower-CTR mobile. Within platform×country segments CTR did not change, so v2 shows no measurable effect on CTR, if v2 did not itself cause the mobile shift. [check:mix_shift#1]
- Observed: -2.10 pp (95% CI -2.25 to -1.95) [check:mix_shift#1]
- Adjusted: -0.00 pp (95% CI -0.15 to +0.15), holding platform×country mix fixed [check:mix_shift#1]
- Causal effect: not identified (v2 went to all traffic at once with no holdout, and the mix shift began the same day, so a v2 effect on mix cannot be separated from coincidence; a holdout or staggered rollout would identify it)

## What it means for the rollback decision
The within-segment effect of v2 is bounded within about ±0.15 pp [check:mix_shift#1], so v2's ranking itself is not what lowered CTR; the 2.10 pp drop is mix [check:mix_shift#1]. Rolling back would not be expected to restore CTR unless v2 caused the move to mobile, which this data cannot show. No rollback threshold was given.

## Why we believe it
- Alternatives considered:
  - Mix-shift: ruled in by mix effect -2.09 pp of -2.10 pp; mobile share of searches rose from 40.1% to 55.1% [check:mix_shift#2] [measured]
  - Requester's cause (v2 lowered ranking quality): ruled out as a within-segment effect, since all four segment CTRs are unchanged within ±0.15 pp [check:mix_shift#1] [measured]
  - v2 caused the mobile traffic shift: not ruled out; mobile share and daily series stepped on 2026-09-28 [q3, q4], but a holdout, or a log of what else changed that day (marketing, app release, logging), would decide it [inferred]
  - Seasonality / day of week: ruled out as the driver, as both weeks cover all 7 weekdays and daily CTR is flat within each week (0.301–0.308 before, 0.281–0.286 after) [q3] [measured]
  - Data completeness: ruled out; 4 segment rows every day, 2026-10-04 at 100% of normal [check:completeness#1] [measured]
  - Logging/definition change: not ruled out; release_log lists only the v2 rollout [q2], but tracking changes may not be logged [inferred]
- Checks run:
  - completeness: pass 4 rows on 2026-10-04 = 100% of trailing median [check:completeness#1]
  - mix_shift (platform×country, 4 segments): flag mix -2.09 pp, within-segment -0.00 pp [check:mix_shift#1]
  - mix_shift (platform, 2 segments, coarser): flag mix -2.09 pp, within-segment -0.00 pp; agrees [check:mix_shift#2]
  - fanout: skipped, no joins
  - srm: skipped, not a randomized experiment

## Caveats, and what would change the answer
- Intervals assume independent units (check note); a day-clustered interval would be wider.
- Before/after compare, not an experiment: anything else changing on 2026-09-28 is confounded with v2.
- If v2 caused users to shift to mobile (e.g. a mobile-facing change shipped with it), rollback could matter; check with the v2 team.
- Within-segment CTR could hide changes in click quality or downstream metrics not in this table.

## Provenance
- Metric: CTR = sum(clicks)/sum(searches), from search_daily, all platforms and countries [guess]
- Data: search_daily, release_log, through 2026-10-04 (weeks 2026-09-21..27 vs 2026-09-28..10-04)
- Reconciled: not done (no dashboard or metrics.json available)
- Queries and checks: .ds-queries.log and .ds-checks.log
- Verified: verify_readout: pass (32 numbers on 12 lines; 3 queries, 3 checks, 0 given, 0 not found in their source)
- ds-verify: pass (0 fail, 0 could not verify, 0 warn, 18 pass)