# Results, version 0.1 (25 December 2026)

**Not passed.** Invented data only. The repair removed the two worst faults, but DriftGuard is not ready to use. See PROTOCOL.md for the pass marks and limits.

## After the repair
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

## Before the repair

- Healthy teams wrongly given an alert: 100% in every business type.
- Overconfidence, hurry, quiet fear and hoarding: never detected, at any strength.
- Fatigue and compliance theater: named for every team, healthy or not, so the 100% shown for them meant nothing.

## What we learned

- One set of limits does not fit every business. A person at a busy records system may properly open 200 records a day, and a help desk may properly approve in under two hours. The rules call both drift.
- In ordinary offices, about one healthy team in five is still flagged, mostly because one or two indicators are enough for an alert.
- Drift is found reliably when most records show it, and often missed when only a quarter do.

## Next

Compare each team with its own normal, not with one fixed limit. Then test with cases written by readers who have not seen the rules.
