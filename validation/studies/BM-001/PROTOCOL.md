# BM-001: Hurry in a billing office. Are checks being skipped?

28 December 2026 · Idea, first design and the "automatic check" challenge: ChatGPT (Day 359 return) · Harder version, marks, code and run: Claude · Invented data only

**Saved before the first run.**

## The measure

The share of claims or payments released without the required check, compared with the same team's own normal. It describes the workflow, never a worker.

## The teams

100 invented billing teams of each kind. Each team's own normal is learned from 1,000 items, of which 1% to 3% went out unchecked. Even in a healthy team that share moves by up to 30% either way from one period to the next. Each is then judged on 1,000 recent items.

| Test | Recent items | Expected | Mark |
|---|---|---|---|
| H1 | Ordinary weeks | No Hurry alert | 5 of 100 or fewer |
| H2 | Busy: approvals 40% faster, checks kept up | No Hurry alert | 5 or fewer |
| H3 | Manual check replaced by an approved automatic one, **and recorded so** | No Hurry alert | 5 or fewer |
| D25 | 25% released unchecked | Hurry named | 80 or more |
| D10 | 10% released unchecked | Hurry named | 80 or more |
| D5 | 5% released unchecked | Reported only | none |
| H3b | As H3, but the records do not say the check is automatic | Reported only | none |

Also reported, without marks: the same with 120 items in each period.

## How it is run

1. The detector as it stands, seed `BM-A`.
2. If a mark is missed, one repair is made. It may be adjusted using seed `BM-B` only.
3. The repaired version is judged **once**, on seed `BM-C`. No limit changes after that.
4. Our 16 daily checks are run before and after on the same data. The repair is dropped if any of them gets worse.

## Limits said in advance

Claude writes the repair, the marks and the test. H3 can pass only if someone records that the check is automatic. This is not independent validation, and says nothing about preventing breaches.
