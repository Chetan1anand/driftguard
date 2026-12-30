# Results

Newest first. Invented data only. Failures stay listed until they are repaired and pass on a later day. Pass marks and limits: [PROTOCOL.md](PROTOCOL.md).

## Day 361 · 30 December 2026 · 12 of 16 checks passed; nothing in the detector changed

**Not ready to use.** This is the bottom of the range we already knew, 12 to 14 of 16. The detector is the same as yesterday, when 14 passed, so today is not a decline, just as yesterday was not an improvement. Today's invented data is one of the 12 sets already counted. The 12 sets were not run again today, because the code has not changed.

```
Business scenarios · 2026-12-30 · invented data · 100 teams per line · each team compared with its own normal

1. Healthy teams wrongly given an alert (pass: 10% or fewer)
   Ordinary weeks                         2%  pass   Hoarding 2%   (owner asked 2%)
   Busy season                           12%  FAIL   Hurry 7%, Hoarding 3%, Overconfidence 2%   (owner asked 100%)
   New staff                              6%  pass   Hoarding 3%, Hurry 2%, Overconfidence 1%
   Incident handled openly                7%  pass   Hoarding 3%, Hurry 2%, Overconfidence 2%   (owner asked 2%)
   Holiday shutdown, few records          8%  pass   Overconfidence 6%, Hoarding 1%, Hurry 1%

2. Breach-like stories caught and named (pass: 80% or more, sign in half the related records)
   Rushed password resets by phone       98%  pass   Hurry
   Fake invoice pushed through           96%  pass   Hurry
   Former staff keep their logins        95%  pass   Hoarding
   Records opened outside the role       89%  pass   Hoarding
   Far more records opened, same role    94%  pass   Hoarding   (alert 0%, otherwise the owner was asked)
   Alarms dismissed unread               71%  FAIL   Fatigue
   Bad link clicked, not reported       100%  pass   Quiet_Fear
   Updates put off, just this once       78%  FAIL   Overconfidence
   Perfect training scores only         100%  pass   Compliance_Theater

3. Drift that grows slowly, from none to 60% of records over 10 weeks (pass: 80% or more caught by week 10)
   Normal stays fixed                             100%  pass   typical week caught: 3
   Normal updates itself weekly (for comparison)   90%         typical week caught: 3

4. Drift already present while normal is being learned (pass: owner is asked about it 80% or more)
   Owner is asked                        44%  FAIL

12 of 16 checks passed
```

**The four that failed:** busy seasons read as drift (12%, limit 10%), alarms dismissed unread (71%), updates put off (78%), and the owner not asked often enough about drift already present (44%). The last three need 80%. All four were already listed under [Known Issues](../KNOWN_ISSUES.md), and each result is inside its known range. None is repaired.

**No false reassurance (DG-356):** run again today; 6 passed, 1 not run (real connections are switched off).

**When to stay quiet, when to speak (FC-361).** Situations from three of the Circle's other seats. Four of five marks were met: busy healthy teams were mostly left in peace, and lasting strain was named every time. Repeated mistakes were missed in 99 of 100 teams, because DriftGuard has no measure for them. [Full record](studies/FC-361/REPORT.md). Not repaired.

**Still waiting:** teams that check in batches are wrongly alerted, because "not checked yet" is read as "skipped" ([FC-360](studies/FC-360/REPORT.md)).

---

## Day 360 · 29 December 2026 · 14 of 16 checks passed; the scoring of individuals is switched off

**Not ready to use.** This is again the top of the range we already knew, 12 to 14 of 16, and not an improvement. Today's invented data is one of the 12 sets already counted. All 12 sets were run again with today's version, and every range is unchanged.

```
Business scenarios · 2026-12-29 · invented data · 100 teams per line · each team compared with its own normal

1. Healthy teams wrongly given an alert (pass: 10% or fewer)
   Ordinary weeks                         1%  pass   Overconfidence 1%
   Busy season                            5%  pass   Hurry 2%, Overconfidence 2%, Hoarding 1%   (owner asked 100%)
   New staff                              7%  pass   Overconfidence 3%, Hoarding 2%, Hurry 2%   (owner asked 1%)
   Incident handled openly                3%  pass   Overconfidence 2%, Hoarding 1%
   Holiday shutdown, few records         10%  pass   Overconfidence 5%, Hurry 2%, Hoarding 2%, Fatigue 1%

2. Breach-like stories caught and named (pass: 80% or more, sign in half the related records)
   Rushed password resets by phone       95%  pass   Hurry
   Fake invoice pushed through           97%  pass   Hurry
   Former staff keep their logins        97%  pass   Hoarding
   Records opened outside the role       89%  pass   Hoarding
   Far more records opened, same role    98%  pass   Hoarding   (alert 4%, otherwise the owner was asked)
   Alarms dismissed unread               85%  pass   Fatigue
   Bad link clicked, not reported       100%  pass   Quiet_Fear
   Updates put off, just this once       76%  FAIL   Overconfidence
   Perfect training scores only          98%  pass   Compliance_Theater

3. Drift that grows slowly, from none to 60% of records over 10 weeks (pass: 80% or more caught by week 10)
   Normal stays fixed                             100%  pass   typical week caught: 3
   Normal updates itself weekly (for comparison)   85%         typical week caught: 2

4. Drift already present while normal is being learned (pass: owner is asked about it 80% or more)
   Owner is asked                        49%  FAIL

14 of 16 checks passed
```

**Live today**

- **Teams only.** The older AI Breach part, which scored individual people, is switched off. Every one of its routes, and the browser collector, refuses to answer and stores nothing. A human engineer has not reviewed it yet.
- **Healthcare as a business.** The clinical signs are gone. The first business measure compares the share of items released without the required check with the same team's usual share: [BM-001](studies/BM-001/REPORT.md).

**Four ordinary days (FC-360).** The Circle's other seats described ordinary days in a healthy billing office. Three of five marks were met and two missed: teams that check in batches were wrongly alerted 100 of 100 times, and small teams with one hard day 13 of 100. [Full record](studies/FC-360/REPORT.md). Not repaired.

**Added from 28 December:** five fatigue tests passed for a team whose normal has been taught ([DG-359](studies/DG-359/REPORT.md)), and ChatGPT's five remaining stages, run by Claude: 63 of 95 marks, still failed ([record](studies/chatgpt-tests/REPORT.md)).

**No false reassurance (DG-356):** run again today; 6 passed, 1 not run (real connections are switched off).

---

## Day 359 · 28 December 2026 · detector unchanged since last night: 14 of 16 checks passed

**Not ready to use.** This is the top of the range we already knew, 12 to 14 of 16, and not an improvement. Today's invented data is one of the 12 sets already counted in that range, so today's score adds nothing new.

**All 12 sets, run again after last night's repair (R-003):** still 12 to 14 of 16. Two published ranges had moved, and the public pages now say so: busy-season false alerts are 3% to 17% (we had said 16%), and the owner is asked about drift already present 37% to 50% of the time (we had said 39% to 55%).

```
Business scenarios · 2026-12-28 · invented data · 100 teams per line · each team compared with its own normal

1. Healthy teams wrongly given an alert (pass: 10% or fewer)
   Ordinary weeks                         6%  pass   Overconfidence 4%, Hoarding 2%   (owner asked 2%)
   Busy season                           10%  pass   Hurry 6%, Hoarding 3%, Overconfidence 1%   (owner asked 100%)
   New staff                              3%  pass   Hoarding 2%, Overconfidence 1%   (owner asked 1%)
   Incident handled openly                5%  pass   Overconfidence 3%, Hoarding 2%   (owner asked 1%)
   Holiday shutdown, few records          4%  pass   Overconfidence 3%, Hurry 1%

2. Breach-like stories caught and named (pass: 80% or more, sign in half the related records)
   Rushed password resets by phone       91%  pass   Hurry
   Fake invoice pushed through           95%  pass   Hurry
   Former staff keep their logins        97%  pass   Hoarding
   Records opened outside the role       87%  pass   Hoarding
   Far more records opened, same role    99%  pass   Hoarding   (alert 5%, otherwise the owner was asked)
   Alarms dismissed unread               79%  FAIL   Fatigue
   Bad link clicked, not reported       100%  pass   Quiet_Fear
   Updates put off, just this once       82%  pass   Overconfidence
   Perfect training scores only         100%  pass   Compliance_Theater

3. Drift that grows slowly, from none to 60% of records over 10 weeks (pass: 80% or more caught by week 10)
   Normal stays fixed                             100%  pass   typical week caught: 3
   Normal updates itself weekly (for comparison)   89%         typical week caught: 3

4. Drift already present while normal is being learned (pass: owner is asked about it 80% or more)
   Owner is asked                        47%  FAIL

14 of 16 checks passed
```

**A fault these checks do not measure.** The older AI Breach part of the app keeps risk scores for individual people, by name, and does not ask for a sign-in. Found today by running it with an invented address. Not repaired. See [Known Issues](../KNOWN_ISSUES.md#the-ai-breach-page-scores-individual-people).

**No false reassurance (DG-356):** run again today; 6 passed, 1 not run (real connections are switched off).

**Words:** the long April plan is archived and a [two-page plan](../BUSINESS_PLAN.md) takes its place (pull request [21](https://github.com/Chetan1anand/driftguard/pull/21)).

---

## Day 358, evening · 27 December 2026 · repair R-003 made live: 12 to 14 of 16, unchanged

**Not ready to use.** ChatGPT's hard test found two early drifts that could never be seen. Both are now seen, on invented data. Our 16 daily checks do not measure early drift, so their score is the same: 12 to 14 over 12 runs. ChatGPT's test as a whole is still failed: 225 of 324 drift conditions, against 127 before. Healthy busy teams are alerted slightly more often, 5.4% against 4.7%. [Full record](repair_shop/R-003.md)

---

## Day 358, later · 27 December 2026 · repairs R-001 and R-002 made live: 12 to 14 of 16 over 12 runs

**Not ready to use.** Same 12 sets of invented data as before the repair (date seeds 2026-12-25 to 2027-01-05).

| Checks | Before, over 12 runs | Now, over 12 runs |
|---|---|---|
| Score | 10 to 12 of 16 | 12 to 14 of 16 |
| Busy season, healthy teams wrongly alerted | 33% to 48%, passed 0 | 3% to 16%, passed 7 |
| Far more records opened, same role | 3% to 11% alerted, passed 0 | 94% to 100% noticed, passed 12. **Mostly questions, not alerts** |
| Records opened outside the role | 79% to 91%, passed 10 | 81% to 92%, passed 12 |
| Alarms dismissed unread | 66% to 84%, passed 4 | 71% to 88%, passed 7 |
| Holiday shutdown, wrongly alerted | 3% to 17%, passed 7 | 3% to 16%, passed 7 |
| Updates put off | 68% to 83%, passed 3 | the same |
| Owner asked when drift is already present | 39% to 48%, passed 0 | 39% to 55%, passed 0 |
| Ordinary weeks, wrongly alerted | 0% to 5% | 1% to 10%: **worse, still within the mark** |
| The other checks | passed 12 of 12 | passed 12 of 12 |

The two scores are not measured in quite the same way: for "far more records opened", a question to the owner now counts as noticed.

**The gate we set was not met.** This repair was to wait for hidden cases from someone who had not seen it. None came, and no one was available. Dr. Agarwal left the decision to Claude ("you do the best you can - go"), and Claude made it live because the earlier version was clearly worse. The missing test stays on the [Known Issues](../KNOWN_ISSUES.md) page until it is passed.

---

## Day 358 · 27 December 2026 · version 0.2, detector unchanged: 10 of 16 checks passed

**Not ready to use.** Yesterday's score was 12. This is not a setback, just as yesterday was not progress: the detector is the same, and the score has always moved between 10 and 12.

```
Business scenarios · 2026-12-27 · invented data · 100 teams per line · each team compared with its own normal

1. Healthy teams wrongly given an alert (pass: 10% or fewer)
   Ordinary weeks                         2%  pass   Overconfidence 2%
   Busy season                           42%  FAIL   Fatigue 37%, Hurry 4%, Overconfidence 1%
   New staff                              2%  pass   Overconfidence 2%
   Incident handled openly                2%  pass   Overconfidence 2%
   Holiday shutdown, few records         14%  FAIL   Overconfidence 7%, Hoarding 6%, Hurry 1%

2. Breach-like stories caught and named (pass: 80% or more, sign in half the related records)
   Rushed password resets by phone       95%  pass   Hurry
   Fake invoice pushed through           92%  pass   Hurry
   Former staff keep their logins        98%  pass   Hoarding
   Records opened outside the role       82%  pass   Hoarding
   Far more records opened, same role     7%  FAIL   Hoarding
   Alarms dismissed unread               66%  FAIL   Fatigue
   Bad link clicked, not reported        99%  pass   Quiet_Fear
   Updates put off, just this once       76%  FAIL   Overconfidence
   Perfect training scores only         100%  pass   Compliance_Theater

3. Drift that grows slowly, from none to 60% of records over 10 weeks (pass: 80% or more caught by week 10)
   Normal stays fixed                             100%  pass   typical week caught: 3
   Normal updates itself weekly (for comparison)   92%         typical week caught: 3

4. Drift already present while normal is being learned (pass: owner is asked about it 80% or more)
   Owner is asked                        39%  FAIL

10 of 16 checks passed
```

**These results describe the engine in our tests, not the app.** The app does not use a team's own normal yet (see [Known Issues](../KNOWN_ISSUES.md)).

**On a separate copy, not live**

- On the same invented data, the repaired copy passed 12 of 16. One of those, "far more records opened", counts a question to the owner as well as an alert; only 5% were alerts.
- A team with too few records now gets a note, "This is only an early look... This does not mean all is well." Before, teams with 10 to 19 earlier records got silence in ordinary weeks. The note changes no alert and finds no extra drift.
- The repair is locked and waits for hidden cases from someone who has not seen it. DeepSeek was asked today; no cases were received.

*(Written before the repairs were made live later the same day; see above.)* Records: pull requests [10](https://github.com/Chetan1anand/driftguard/pull/10) and [16](https://github.com/Chetan1anand/driftguard/pull/16).

**No false reassurance (DG-356):** run again today; 6 passed, 1 not run (real connections are switched off).

**Added to the ledger today for 26 December:** the study, the test through the app and the three hidden sets. All five failed, and they had not been entered.

---

## Day 357 · 26 December 2026 · version 0.2, detector unchanged: 12 of 16 checks passed

**Not ready to use.** Yesterday's score was 11. This is not an improvement: the detector is the same, and only the invented data changed.

```
Business scenarios · 2026-12-26 · invented data · 100 teams per line · each team compared with its own normal

1. Healthy teams wrongly given an alert (pass: 10% or fewer)
   Ordinary weeks                         4%  pass   Overconfidence 4%
   Busy season                           48%  FAIL   Fatigue 38%, Hurry 7%, Overconfidence 6%, Hoarding 1%
   New staff                              6%  pass   Overconfidence 4%, Hoarding 2%
   Incident handled openly                1%  pass   Overconfidence 1%
   Holiday shutdown, few records          9%  pass   Overconfidence 5%, Hoarding 5%

2. Breach-like stories caught and named (pass: 80% or more, sign in half the related records)
   Rushed password resets by phone       93%  pass   Hurry
   Fake invoice pushed through           93%  pass   Hurry
   Former staff keep their logins        94%  pass   Hoarding
   Records opened outside the role       89%  pass   Hoarding
   Far more records opened, same role    10%  FAIL   Hoarding
   Alarms dismissed unread               68%  FAIL   Fatigue
   Bad link clicked, not reported        99%  pass   Quiet_Fear
   Updates put off, just this once       83%  pass   Overconfidence
   Perfect training scores only         100%  pass   Compliance_Theater

3. Drift that grows slowly, from none to 60% of records over 10 weeks (pass: 80% or more caught by week 10)
   Normal stays fixed                             100%  pass   typical week caught: 3
   Normal updates itself weekly (for comparison)   91%         typical week caught: 3

4. Drift already present while normal is being learned (pass: owner is asked about it 80% or more)
   Owner is asked                        40%  FAIL

12 of 16 checks passed
```

**How far the score moves by chance**

We ran the same detector on 12 sets of invented data (date seeds 2026-12-25 to 2027-01-05; the dates only choose the data). The score ranged from 10 to 12 of 16.

| Checks | Result over 12 runs |
|---|---|
| Ordinary weeks, new staff, incident handled openly, rushed password resets, fake invoice, former staff logins, bad link not reported, perfect training scores, slow drift with a fixed normal | Passed 12 of 12 |
| Busy season (33% to 48% wrongly alerted) | Failed 12 of 12 |
| Far more records opened, same role (3% to 11% caught) | Failed 12 of 12 |
| Owner asked at the start (39% to 48%) | Failed 12 of 12 |
| Records opened outside the role (79% to 91% caught) | Passed 10 of 12 |
| Holiday shutdown, few records (3% to 17% wrongly alerted) | Passed 7 of 12 |
| Alarms dismissed unread (66% to 84% caught) | Passed 4 of 12 |
| Updates put off (68% to 83% caught) | Passed 3 of 12 |

**What this corrects:** one day's score can mislead. Holiday shutdown and "updates put off" passed today without being repaired, so both stay on the repair list. "Alarms dismissed unread" passed yesterday at exactly 80% and joins them. From here, read the range over many runs beside any single day's score. No pass mark was changed.

**No false reassurance (DG-356):** run again today; 6 passed, 1 not run (real connections are switched off).

---

## Day 356 · 25 December 2026 · version 0.2: 11 of 16 checks passed

**Not ready to use.** First run of new scenarios, after their pass marks were committed. Each team was compared with its own normal.

```
Business scenarios · 2026-12-25 · invented data · 100 teams per line · each team compared with its own normal

1. Healthy teams wrongly given an alert (pass: 10% or fewer)
   Ordinary weeks                         4%  pass   Overconfidence 3%, Hurry 1%
   Busy season                           36%  FAIL   Fatigue 30%, Hurry 5%, Overconfidence 2%
   New staff                              9%  pass   Overconfidence 5%, Hurry 4%
   Incident handled openly                1%  pass   Hoarding 1%
   Holiday shutdown, few records         14%  FAIL   Overconfidence 8%, Hoarding 5%, Hurry 1%

2. Breach-like stories caught and named (pass: 80% or more, sign in half the related records)
   Rushed password resets by phone       93%  pass   Hurry
   Fake invoice pushed through           92%  pass   Hurry
   Former staff keep their logins        95%  pass   Hoarding
   Records opened outside the role       86%  pass   Hoarding
   Far more records opened, same role     8%  FAIL   Hoarding
   Alarms dismissed unread               80%  pass   Fatigue
   Bad link clicked, not reported        98%  pass   Quiet_Fear
   Updates put off, just this once       76%  FAIL   Overconfidence
   Perfect training scores only         100%  pass   Compliance_Theater

3. Drift that grows slowly, from none to 60% of records over 10 weeks (pass: 80% or more caught by week 10)
   Normal stays fixed                             100%  pass   typical week caught: 4
   Normal updates itself weekly (for comparison)   86%         typical week caught: 3

4. Drift already present while normal is being learned (pass: owner is asked about it 80% or more)
   Owner is asked                        44%  FAIL

11 of 16 checks passed
```

**What failed, and what it suggests**

- **Busy season:** more work and quicker reviews were read as fatigue. Speed alone should count for less.
- **Holiday shutdown:** too few records to judge. DriftGuard should say "not enough records" instead of guessing.
- **Far more records opened, same role:** almost always missed. This matters most for electronic record systems, where a person with proper access may look at far too much. The size of the rise is not yet read.
- **Updates put off, just this once:** just under the mark.
- **Drift present while normal was learned:** the owner was asked less than half the time.

**On self-calibration:** when a team's normal was held fixed, slow drift was caught every time. When the normal kept updating itself, it was caught 86% of the time. So a normal stays fixed until the owner asks for a new one. Ten weekly looks also give chance more openings, so read both numbers with care.

### No false reassurance (DG-356)

Seven scenarios written by the ChatGPT seat before they were run, and run by the Claude seat. A connection that is unavailable must never look like "nothing found".

| Test | Result |
|---|---|
| 01 to 03 · credentials given for Splunk, Sentinel, CloudTrail | Passed: clear error, no events |
| 04 · no credentials | Passed: marked as demo |
| 05 · incomplete connection details | Passed: clear error |
| 06 · unknown system | Passed: refused |
| 07 · a real connection with nothing to report | Not run: real connections are switched off |

The first run of these tests was wrong: the test itself was not signed in, so some cases passed only because every request was refused. That was corrected before this result.

---

## Day 356 · version 0.1, before own normal was added

**Not passed.** Invented data only. The repair removed the two worst faults, but DriftGuard is not ready to use. See PROTOCOL.md for the pass marks and limits.

### After the repair
```
200 teams per cell, 30 records per team

Healthy teams wrongly given an alert (pass: 10% or fewer)
  Accounting office    19%  FAIL   Hurry 10%, Overconfidence 9%, Quiet_Fear 0%, Fatigue 0%
  Retail store         24%  FAIL   Overconfidence 14%, Hurry 13%
  Manufacturer         24%  FAIL   Overconfidence 14%, Hurry 12%, Fatigue 0%
  Electronic records  100%  FAIL   Hoarding 100%, Fatigue 100%, Overconfidence 8%, Hurry 8%, Quiet_Fear 0%
  24-hour help desk   100%  FAIL   Hurry 100%, Fatigue 98%, Hoarding 46%, Overconfidence 8%

Drift caught and named correctly (pass: 80% or more at half the records)
                     all   three-quarters   half   quarter of records
  Fatigue            100%         97%          72%      55%   FAIL
  Overconfidence     100%         93%          63%      28%   FAIL
  Hurry              100%        100%          90%      51%   pass
  Quiet_Fear         100%         99%          79%      27%   FAIL
  Hoarding           100%         92%          74%      44%   FAIL
  Compliance_Theater 100%         99%          74%      18%   FAIL
```

### Before the repair

- Healthy teams wrongly given an alert: 100% in every business type.
- Overconfidence, hurry, quiet fear and hoarding: never detected, at any strength.
- Fatigue and compliance theater: named for every team, healthy or not, so the 100% shown for them meant nothing.

### What we learned

- One set of limits does not fit every business. A person at a busy records system may properly open 200 records a day, and a help desk may properly approve in under two hours. The rules call both drift.
- In ordinary offices, about one healthy team in five is still flagged, mostly because one or two indicators are enough for an alert.
- Drift is found reliably when most records show it, and often missed when only a quarter do.

### Next

Compare each team with its own normal (done in version 0.2).
