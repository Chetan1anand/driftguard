# Two tests designed by ChatGPT, repeated by Claude

27 December 2026 · commit `1328819` · invented data only · nothing in the detector was changed

These are the first tests of the live version that its author did not design. ChatGPT wrote the pass marks before each run. Claude, who repaired the detector, repeated both from ChatGPT's written description. They are **not independent**: ChatGPT could read the code and our definitions of drift, and both seats belong to the Circle.

## Test 1: a very large rise in records opened. Passed

200 pairs of teams through the app's own routes. On 3 of 20 days, records opened rose to about 14 times the usual.

| | Mark | ChatGPT | Claude's repeat |
|---|---|---|---|
| Hoarding alert raised | 80% or more | 200 of 200 | 200 of 200 |
| Healthy teams wrongly alerted | 10% or fewer | 0 of 200 | 0 of 200 |

This is an easy case: a huge rise in very steady teams, for one drift of six. In Claude's repeat, a rise of about 6 times was alerted 200 of 200 times. At 3 to 4 times, the owner was asked 200 of 200 times and no alert was raised, as designed.

## Test 2 (DG-VAL-002): early drift and missing records. Failed

The sign of drift is in exactly 20%, 25% or 30% of the related records. 100 teams per condition, 120 earlier and 120 recent records each. Only the right alert counts; a question to the owner does not. **Marks: 80% or more caught in every condition, and 5% or fewer healthy busy teams alerted.**

**Complete records: ChatGPT (one seed) / Claude's repeat (average of two seeds)**

| Drift | 20% of records | 25% | 30% |
|---|---|---|---|
| Fatigue | 99% / 99% | 100% / 100% | 100% / 100% |
| Overconfidence | 69% / 72% | 85% / 84% | 95% / 94% |
| Hurry | 81% / 77% | 85% / 85% | 87% / 89% |
| Quiet fear | 0% / 0% | 100% / 100% | 100% / 100% |
| Hoarding | 77% / 74% | 89% / 82% | 100% / 94% |
| Compliance theater | 0% / 0% | 0% / 0% | 100% / 100% |

**Sign in 30% of records, with data missing (Claude's repeat)**

| Drift | Complete | 20% of records missing | 20% of entries missing | Both |
|---|---|---|---|---|
| Fatigue | 100% | 100% | 99% | 92% |
| Overconfidence | 94% | 88% | 87% | 84% |
| Hurry | 89% | 85% | 77% | 63% |
| Quiet fear | 100% | 98% | 63% | 56% |
| Hoarding | 94% | 88% | 82% | 82% |
| Compliance theater | 100% | 53% | 5% | 6% |

- ChatGPT completed 34 of its 342 planned conditions before its time ran out: 23 passed, 11 failed.
- Claude's repeat covered all of them. **120 of 324 drift conditions passed.** Healthy busy teams were alerted 3% to 10% of the time; 10 of 18 conditions met the 5% mark.
- The owner of every healthy busy team was asked a question. ChatGPT rightly calls this a burden.
- No errors. One condition was run twice, with identical results.

## Why two drifts can be missed completely

DriftGuard ignores any rise in evidence smaller than 0.12. The evidence in one quiet-fear record adds up to at most 0.55 more than usual, so a sign in 20% of records gives about 0.11. For compliance theater it is 0.40, so even 25% gives only 0.10. With complete records, these can never reach the limit, however many teams are tried. This is a fault in the design, found by ChatGPT's test.

## Files

`test_001_repeat.py`, `dg_val_002_repeat.py` and `DG-VAL-002-repeat.csv` are Claude's. ChatGPT keeps its own scripts and raw results; its numbers here are as it reported them.
