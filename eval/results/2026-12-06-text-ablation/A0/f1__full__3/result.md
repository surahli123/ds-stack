## Answer
Headline: -0.00 pp (-0.15 to +0.15) [check:mix_shift#1]
Overall CTR fell 2.10 pp, but essentially all of it is a shift in traffic toward lower-CTR mobile. CTR within each platform×country segment did not move, so v2 shows no measurable CTR effect, if v2 didn't cause the mix shift. [check:mix_shift#1]
- Observed: -2.10 pp (-2.25 to -1.95), from 30.42% to 28.32% [check:mix_shift#1]
- Adjusted: -0.00 pp (-0.15 to +0.15), holding platform×country mix fixed (mix effect -2.09 pp) [check:mix_shift#1]
- Causal effect: not identified (v2 went to all traffic at once with no holdout, so ranker is perfectly confounded with the week)

## What it means for the rollback decision
Rolling back would not recover the observed 2.1 pp drop: it comes from mix, and within-segment CTR changed by at most about 0.15 pp either way [check:mix_shift#1]. The question to settle is why mobile share rose, from 40.1% to 55.1% of searches [check:mix_shift#2]; if v2 caused that, the picture changes.

## Why we believe it
- Alternatives considered:
  - Mix-shift (desktop to mobile): ruled in by decomposition, mix share 100% at platform×country grain and at platform grain [check:mix_shift#1, check:mix_shift#2] [measured]
  - v2 lowered CTR within segments: ruled out as larger than about 0.15 pp by the within-segment interval [check:mix_shift#1] [measured]
  - v2 caused the mobile shift (e.g. via a changed search surface): not ruled out; needs a holdout or a traffic-source/release-log check for another change that day. The release log has one entry only [q1] [inferred]
  - Seasonality/day of week: not ruled out as a cause of the mix shift; both windows are Mon–Sun and daily search volume looks flat across both weeks [q2], but only two weeks of history exist [inferred]
  - Data completeness: not ruled out; both weeks have 7 days of data [q2], but the formal check could not run [check:completeness#1] [inferred]
  - Logging/definition change: not ruled out; no other entries in the release log [q1] [inferred]
- Checks run:
  - mix_shift (platform×country): flag, mix dominates [check:mix_shift#1]
  - mix_shift (platform, coarser): flag, same result [check:mix_shift#2]
  - completeness: could not run, only 1 earlier period [check:completeness#1]
  - fanout, srm: skipped, no joins and no randomized assignment

## Caveats, and what would change the answer
- Only two weeks of data, and the cause of the mix shift is unknown. A mobile traffic-source change, an app or UI change, or a v2 effect on platform usage would change the interpretation.
- The interval assumes independent searches and ignores daily clustering, so it is somewhat optimistic.
- A staged rollout or holdout would identify the causal effect.

## Provenance
- Metric: CTR = sum(clicks)/sum(searches), from search_daily, all platforms and countries [guess]
- Data: search_daily, release_log, through 2026-10-04
- Reconciled: not done (no dashboard or metrics.json available)
- Queries and checks: .ds-queries.log, .ds-checks.log
- Verified: verify_readout: pass (21 numbers on 9 lines; 2 queries, 3 checks, 0 given, 0 not found in their source); ds-verify: pass (0 fail, 0 could not verify, 0 warn, 19 pass)