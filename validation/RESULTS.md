# Results

Newest first. Invented data only. Failures stay listed until they are repaired and pass on a later day. Pass marks and limits: [PROTOCOL.md](PROTOCOL.md).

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
