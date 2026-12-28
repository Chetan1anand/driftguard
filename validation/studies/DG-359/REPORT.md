# DG-359: result

28 December 2026 · Detector `cf9d02e`, unchanged · [Plan and marks](PROTOCOL.md), saved before the first run · Invented data only

**All five tests passed, for a team whose own normal has been taught.** Design and marks are ChatGPT's; Claude wrote the code and ran it. Both seats belong to the Circle, so this is not independent validation.

| Test | Expected | 1,000 records (judged) | 120 records (apart) |
|---|---|---|---|
| 01 Normal work | No fatigue alert | 0 of 100 | 0 of 100 |
| 02 Threefold work, checks kept up | No fatigue alert | 0 of 100 | 0 of 100 |
| 03 Weak checks in 25% of reviews | Fatigue named | 100 of 100 | 100 of 100 |
| 04 The same, 15% of records missing | Fatigue named | 100 of 100 | 97 of 100 |
| 05 Checks return to normal | Score falls | 100 of 100 | 100 of 100 |

After recovery, fatigue was named for no team. The same input gave the same answer in two full runs.

## What it does not show

1. **With fixed limits, the same healthy team fails.** Where no normal was taught, fatigue was named for **100 of 100 healthy teams**, in ordinary work and in busy work. Most of the app's screens still work this way.
2. **The owner of every busy team is asked a question** (100 of 100 in test 02). No alert, but still a burden.
3. **One kind of fatigue was missed completely.** Alerts dismissed unread in 25% of access records: 0 of 100. See below.
4. The sign is a strong one: very short, unvarying, rubber-stamped reviews, all three together.

## Found after the run

**Why dismissed alerts were missed.** Our healthy records simply leave out the entry "dismissed". The detector then treats the earlier records as unknown and falls back on its older rule, which cannot see so mild a rise. When healthy records say plainly "not dismissed", 25% is caught 100 of 100 times. When they leave it out, it is caught 0 of 100 at 25% and 100 of 100 at 50%. Real logs may well leave it out. Nothing was changed.

**Why the first two full runs had different fingerprints.** Every count was the same. On fixed limits, though, the score depends on the time of day the test is run: by up to 0.002 after five minutes and 0.04 after a day. No name changed. With a team's own normal, answers were identical. The marks were judged only there, so "same input, same answer" is met there and **not** met for scores on fixed limits.

`posthoc.py` repeats the first finding. All counts are in `results.csv`.
