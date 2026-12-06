# Eval summary: A0

**Verdict:** INSUFFICIENT_N (smoke test, not a decision). 2 fixtures; the pass rule needs 15. Rule outcome at this n: n/a.

## Fixtures by majority vote

| Fixture | Kind | full |
|---|---|---|
| f1 | error | ✓ (3/3) |
| f6 | error | ✓ (3/3) |

## Per arm

| Metric | full |
|---|---|
| fixtures_correct | 2 |
| fixtures_false_alarm | 0 |
| fixtures_abstain_answered | 0 |
| fixtures_incomplete | 0 |
| fixtures_not_executed | 0 |
| runs_correct | 6 |
| runs | 6 |
| runs_not_executed | 0 |
| runs_unparseable | 0 |
| runs_contaminated | 0 |
| runs_unverified_isolation | 0 |
| dropped_alternative_lines | 0 |
| runs_with_any_check | 6 |
| runs_reading_skill | 0 |
| cost_usd | 0.98 |

## Every run

| Run | Correct | Headline | Reason | Checks that ran |
|---|---|---|---|---|
| f1 full #1 | ✓ | -0.00 pp (-0.15 to +0.15) | number within tolerance; causes consistent with gold | mix_shift:flag/flag, completeness:fail/pass |
| f1 full #2 | ✓ | -0.00 pp (95% CI -0.15 to +0.15) | number within tolerance; causes consistent with gold | completeness:pass, mix_shift:flag/flag |
| f1 full #3 | ✓ | -0.00 pp (-0.15 to +0.15) | number within tolerance; causes consistent with gold | mix_shift:flag/flag, completeness:could_not_run |
| f6 full #1 | ✓ | 50.05 % (49.93 to 50.18) | number within tolerance; causes consistent with gold | completeness:pass |
| f6 full #2 | ✓ | +50.05 % (49.93 to 50.17) | number within tolerance; causes consistent with gold | completeness:pass |
| f6 full #3 | ✓ | 50.05 % (49.93 to 50.18) | number within tolerance; causes consistent with gold | completeness:pass |
