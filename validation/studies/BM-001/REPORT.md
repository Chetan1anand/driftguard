# BM-001: result

28 December 2026 · [Plan and marks](PROTOCOL.md), saved before the first run · Repair frozen at `a20c678` before the final run · Invented data only

**Before the change: two of five marks missed. After it: all five met**, judged once on fresh data (seed `BM-C`).

Hurry named, of 100 teams, with 1,000 items in each period:

| Test | Mark | Before | After |
|---|---|---|---|
| H1 Ordinary weeks | 5 or fewer | 0 | 0 |
| H2 Busy, checks kept up | 5 or fewer | 0 | 0 |
| H3 Approved automatic check, recorded so | 5 or fewer | **100** | 0 |
| D25 25% released unchecked | 80 or more | 100 | 100 |
| D10 10% released unchecked | 80 or more | **0** | 100 |
| D5 5% released unchecked | none | 0 | 37 |
| H3b Automatic check, not recorded | none | 100 | 100 |

## What changed

- DriftGuard compares the share of items released unchecked with the same team's usual share, and says both numbers in the alert.
- A record can say who did the check: a person, an approved automatic check, or no one.
- When nearly every check vanishes, the alert also asks whether an automatic check took over.

## What did not change

Our 16 daily checks gave exactly the same results before and after, on three days' data.

## What is still weak

- **Small offices.** With 120 items in each period, a rise to 10% was seen in only 24 of 100 teams, and a rise to 5% in 1.
- **An unrecorded automatic check still raises an alert.** Numbers alone cannot tell the difference.
- **Silence is not proof.** With fewer than 30 known items this measure stays quiet and does not yet say so.
- The adjustment run was made on seed `BM-B`; nothing needed adjusting. The healthy teams are simpler than real offices, which may bring more false alerts.
- Claude wrote the marks, the repair and the test. No other seat has written hidden cases, so by our own [repair shop](../../repair_shop/README.md) rules this repair is **not finished**.
