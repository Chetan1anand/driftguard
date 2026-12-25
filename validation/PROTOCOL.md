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
