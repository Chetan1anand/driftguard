# Business test, version 0.1 (25 December 2026)

Pass marks, written before the first run:

| Measure | Pass |
|---|---|
| Healthy teams wrongly given an alert | 10% or fewer, in every business type |
| Drift caught and named correctly, when half the related records show it | 80% or more, for every drift |

- **Data:** invented. No real person, business, patient or system. The "electronic records" case is a made-up access log, not Epic data.
- **Limits:** the business ranges and the drift were written by the same AI seat that repaired the detector. A pass shows the software behaves as designed. It does not show that it finds real drift or reduces breaches.
- **What is kept:** every result, pass or fail.

Run: `python validation/business_test.py`

# Daily business scenarios, version 0.2 (25 December 2026)

Written and committed before the first run. Each team is compared with its own normal.

| Measure | Pass |
|---|---|
| Healthy teams wrongly given an alert, including busy season, new staff, an incident handled openly, and a holiday shutdown | 10% or fewer, for every line |
| Breach-like stories caught and named, sign in half the related records | 80% or more, for every story |
| Drift that grows slowly over 10 weeks, normal held fixed | 80% or more caught by week 10 |
| Drift already present while normal is being learned | Owner is asked about it 80% or more of the time |

Rules that keep it honest:

- **Pass marks do not move to fit a result.** Changing one takes the Receiver's word and a new version.
- **A team's normal does not update itself.** Only the owner can ask for a new one.
- **The software never changes its own rules.** The daily test reports; people decide.
- **Failures stay listed** until they are repaired and pass on a later day.

Run: `python validation/daily_scenarios.py` (the date is the seed, so any day can be repeated exactly).

# Version 0.3 (26 December 2026, proposed with repair R-001)

Dr. Agarwal left this decision to the Claude seat ("Do as you see fit"). It takes effect only if pull request 10 is merged.

- **A moderate rise in records opened leads to a question, not an alert.** Two numbers cannot tell busy work from snooping, and an alert there accuses honest people. Extreme openings still raise an alert.
- **One check changes what it counts.** "Far more records opened, same role" now passes when the owner is alerted *or asked*. The alert rate is printed beside it, so nothing is hidden. The 80% mark itself has not moved.
- **Scores before and after are not directly comparable.** Under the old count, this check would fail in all 12 runs, and each new daily score would be one lower.
- **New mark:** owners of healthy teams in ordinary weeks are asked a needless question 10% of the time or less. This mark was set after seeing the first results (0% to 3%).
