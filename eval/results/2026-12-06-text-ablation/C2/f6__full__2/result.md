## Answer
Headline: 46.0 % (no interval; this is a full-population weekly rate, not a sample estimate)
Search CTR for 2026-10-05 to 2026-10-11 was about 46.0% on external (real-user) traffic, defined as searches with a click divided by searches. The definition is my assumption, and the number moves a lot with it.
- Observed: 46.05 % external-only [q3]. The same week is 47.06 % for non-bot traffic [q5], 41.41 % for all traffic including bots [q4], and 64.5 % if you count clicks per search instead [q3]. [measured]
- Adjusted: not computed (no comparison period or confounder was asked for)
- Causal effect: not identified (this is a descriptive level, not a change; there was no intervention to evaluate)

## What it means for the weekly business review
Report one definition and keep using it. The definition choice moves the number by up to about 6 points (41.4% to 47.1%), which is larger than any plausible week-over-week change. I haven't computed a week-over-week change.

## Why we believe it
- Alternatives considered:
  - Bots inflating or deflating CTR: bots are about 13% of searches and click at about 2% [q1], so including them lowers CTR by about 5 points. They are excluded from the headline. [measured]
  - Clicks per search vs. searches with a click: not ruled out. It depends on which one your dashboard uses. The clicks-per-search figure can exceed the searches-with-click figure because one search can have several clicks. [inferred]
  - Internal traffic: not ruled out. It is about 5% of searches and clicks at roughly 67%. It is probably staff, so the right treatment is unknown. The non-bot figure includes it and the headline doesn't. [inferred]
- Checks run:
  - Date coverage: pass. All 7 days are present for external traffic [q3].
  - Other checks in ds-mode/checks (completeness, SRM, mix shift): skipped, because they apply to comparisons.

## Caveats, and what would change the answer
- There is no metrics.json, so the definition and the traffic filter are my guess. Use the dashboard's definition if it differs.
- If the review's CTR includes bots or counts clicks per search, the number is 41.4% or 64.5%, not 46.0%.

## Provenance
- Metric: searches_with_click / searches, external traffic only, stated here [guess]
- Data: search_daily_v, 2026-10-05 to 2026-10-11, all days complete
- Reconciled: not done (no dashboard or metric spec available)
- Queries and checks: .ds-queries.log, queries q1–q5