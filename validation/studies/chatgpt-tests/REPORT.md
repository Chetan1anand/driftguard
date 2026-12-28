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

---

# ChatGPT's second check: before and after repair R-003 (DG-VAL-002-R1)

27 December 2026 · commits `1328819` and `9dcc1a5` · seed 20261229 · invented data only

**Not finished, and not passed.** ChatGPT ran four of its nine planned stages on both versions, with the same teams and its marks unchanged. Its answer came first; Claude then repeated the same four stages with other invented teams. This is **repeated by another seat, not independent validation**: both seats belong to the Circle.

| | Before R-003 | After R-003 |
|---|---|---|
| ChatGPT: marks passed, of 76 | 29 | **49** |
| Claude's repeat | 30 | **52** |

The 76 marks are 72 drift conditions (80% or more) and 4 healthy busy-season conditions (5% or fewer).

**How to read the tables:** percent caught, before → after. ChatGPT first, then Claude's repeat.

**20% of whole records missing**

| Drift | 20% of records | 25% | 30% |
|---|---|---|---|
| Fatigue | 77 → 77 / 81 → 81 | 93 → 93 / 94 → 94 | 98 → 98 / 96 → 96 |
| Overconfidence | 60 → 60 / 53 → 53 | 77 → 77 / 80 → 80 | 86 → 86 / 91 → 91 |
| Hurry | 39 → 68 / 46 → 71 | 72 → 82 / 68 → 81 | 84 → 87 / 85 → 89 |
| Quiet fear | 43 → 95 / 45 → 96 | 85 → 99 / 83 → 100 | 100 → 100 / 96 → 100 |
| Hoarding | 61 → 61 / 57 → 57 | 81 → 81 / 83 → 83 | 92 → 92 / 93 → 93 |
| Compliance theater | 2 → 98 / 2 → 95 | 14 → 100 / 9 → 100 | 60 → 100 / 57 → 100 |

**20% of entries missing**

| Drift | 20% of records | 25% | 30% |
|---|---|---|---|
| Fatigue | 60 → 63 / 64 → 67 | 90 → 93 / 93 → 95 | 100 → 100 / 100 → 100 |
| Overconfidence | 51 → 51 / 60 → 60 | 73 → 73 / 79 → 80 | 87 → 88 / 86 → 86 |
| Hurry | 23 → 48 / 26 → 68 | 64 → 84 / 69 → 85 | 80 → 90 / 81 → 92 |
| Quiet fear | 0 → 100 / 0 → 97 | 23 → 99 / 19 → 100 | 62 → 100 / 60 → 100 |
| Hoarding | 45 → 48 / 40 → 44 | 65 → 65 / 68 → 69 | 78 → 78 / 80 → 81 |
| Compliance theater | 0 → 71 / 0 → 65 | 0 → 92 / 0 → 96 | 6 → 99 / 3 → 98 |

**Both missing**

| Drift | 20% of records | 25% | 30% |
|---|---|---|---|
| Fatigue | 57 → 58 / 59 → 60 | 82 → 82 / 88 → 89 | 91 → 91 / 92 → 93 |
| Overconfidence | 52 → 53 / 46 → 47 | 75 → 75 / 73 → 74 | 78 → 78 / 78 → 78 |
| Hurry | 23 → 51 / 20 → 49 | 41 → 68 / 45 → 68 | 65 → 81 / 66 → 86 |
| Quiet fear | 8 → 94 / 4 → 89 | 29 → 98 / 37 → 97 | 61 → 100 / 62 → 100 |
| Hoarding | 39 → 41 / 44 → 45 | 60 → 61 / 57 → 58 | 70 → 70 / 68 → 70 |
| Compliance theater | 0 → 63 / 0 → 58 | 3 → 82 / 3 → 86 | 5 → 95 / 15 → 90 |

**Complete records** (Claude's repeat only; we do not have ChatGPT's figures for each drift)

| Drift | 20% of records | 25% | 30% |
|---|---|---|---|
| Fatigue | 96 → 96 | 100 → 100 | 100 → 100 |
| Overconfidence | 71 → 71 | 85 → 85 | 99 → 99 |
| Hurry | 78 → 80 | 90 → 92 | 90 → 90 |
| Quiet fear | 0 → 100 | 100 → 100 | 100 → 100 |
| Hoarding | 74 → 74 | 92 → 92 | 94 → 94 |
| Compliance theater | 0 → 100 | 0 → 100 | 100 → 100 |

**Healthy busy teams wrongly alerted, before → after**

| Stage | ChatGPT | Claude's repeat |
|---|---|---|
| Complete records | 6% → 6% | 7% → 7% |
| 20% of records missing | 7% → 8% | 7% → 7% |
| 20% of entries missing | 3% → 3% | 2% → 3% |
| Both missing | 4% → 5% | 6% → 6% |

- **Better:** quiet fear, compliance theater and hurry. Early hurry is still below the mark.
- **Hardly changed:** overconfidence and hoarding, both often missed when the sign is mild.
- **Slightly worse:** false alerts on healthy busy teams, by one team in 100 in some stages.
- **Still a burden:** the owner of almost every healthy busy team is asked a question.
- The two sets of figures differ by about 3 points on average. The largest gap was early hurry with entries missing: 48% and 68%. Five more sets of teams gave 48% to 63%, so this looks like chance.
- No errors. The repair only adds a second way of finding drift, so it could not make any drift harder to catch.

**Still to run, by ChatGPT:** five stages with 10% missing, seed 20261230, and the identical-input check. No new repair will be made until then.

## The five remaining stages, run by Claude (28 December 2026)

ChatGPT has not yet run these. Claude ran them first, with seed 20261230 and ChatGPT's marks unchanged, so there is nothing yet to compare them with. Versions `1328819` and `cf9d02e`, whose detector is the same as `9dcc1a5`.

| | Before R-003 | After R-003 |
|---|---|---|
| Marks passed, five stages, of 95 | 34 | **63** |
| With Claude's repeat of the first four, all nine, of 171 | 64 | **115** |

**Still failed.** Drift conditions passed, of 15 for each drift:

| Drift | Before | After |
|---|---|---|
| Quiet fear | 5 | 15 |
| Compliance theater | 0 | 14 |
| Fatigue | 12 | 12 |
| Hurry | 3 | 9 |
| Hoarding | 6 | 6 |
| Overconfidence | 5 | 5 |

Healthy busy teams were wrongly alerted 5% to 8% of the time in each stage, against a mark of 5%: 2 of 5 stages passed, against 3 before. The owner of every one was asked a question. No drift condition got worse. No errors. Results: `DG-VAL-002-R1-repeat-five-stages.csv`.
