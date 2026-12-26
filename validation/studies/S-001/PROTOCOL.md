# Study S-001 · Does DriftGuard tell drifting teams from healthy ones, in simulation?

**Plan saved before the first run. 26 December 2026.** Any later change is listed at the end with its reason.

## Questions

1. When drift is strong, does DriftGuard notice it and give it the right name?
2. Does it leave healthy teams in peace?
3. Is it better than a simple statistical rule that anyone could write in an hour?
4. Does it hold up when the data is messy, as real data is?

## What is compared, on the same teams

| Name | What it is |
|---|---|
| Live | DriftGuard as published on `main`, each team against its own normal |
| Repair | Repair R-001, third attempt (`bdbf6ff`), not yet approved |
| Fixed limits | DriftGuard without a learned normal |
| Simple rule | For every number and yes/no in the records, a z-test of recent days against the team's normal, two-sided, 5% error in total (Bonferroni). It says only "something changed". It cannot name a drift |

## Teams

- **Invented only.** Each team gets a new, randomly drawn business. None is one of the ten used in the daily checks.
- 120 records to learn normal, then 60 recent records.
- **Clean:** as drawn. **Messy:** every number is disturbed by a random factor (log-normal, sigma 0.35) and each field is missing 15% of the time, in both the normal and the recent period.
- **Drifting teams:** the six drifts, plus "far more records opened, same role" at three times the usual. The sign appears in 10%, 20%, 30% or 50% of the related records.
- **Healthy teams:** ordinary weeks, busy season, new staff, an incident handled openly.
- 400 teams in each cell. Fixed seed: 20261226.

## Measures

- **Named:** the right drift is among the alerts. Drift teams only.
- **Any alert:** at least one alert of any kind.
- **Asked:** the owner is asked a question. Always reported apart from alerts.
- 95% intervals: Wilson.

## Marks, fixed now

| | Mark |
|---|---|
| P1 Notices | Named 80% or more for **each** of the six drifts at 50%, clean data, with the lower end of the interval at 75% or above |
| P2 Peace | Any alert in 10% or fewer for **each** of the four healthy kinds, clean data |
| P3 Better than simple | Balanced score (any alert in drifting teams at 30% and 50%, minus any alert in healthy teams) at least 10 points above the simple rule, clean data |
| P4 Holds up | P1 and P2 also met on messy data |

DriftGuard passes the study only if P1, P2 and P3 are all met. P4 is reported apart. "Far more records opened" is reported but is not part of P1, because Live and Repair answer it differently.

**What would count against DriftGuard:** P3 not met. That would mean its six-drift design adds only names, not better noticing.

## Limits known in advance

- The invented signs of drift were written by the same AI seat that repaired the detector. High catch rates are partly built in.
- Nothing here involves real people, real records or real breaches.
- The hypothesis about an NI (Nature's Intelligence) and Bhava layer is **not** tested. That needs people, and a separate study.
