# How we build DriftGuard: the Deming way

DriftGuard follows the quality method of **Dr. W. Edwards Deming**, the root of what many call Total Quality Management (TQM): study the system, understand its variation, drive out fear, and improve in small steps that anyone can check.

## The principle: look at the system, not the worker

Dr. Deming taught that most causes of poor quality [belong to the system](https://deming.org/explore/fourteen-points/) and are beyond the workers' power to fix. So DriftGuard reads the work of a team, never the worth of a person, and brings what it sees to the one who can change the system: the owner.

Our rule: **observe the workflow, never judge the worker.**

## His principles in our design

| Dr. Deming | DriftGuard |
|---|---|
| **Drive out fear** (point 8) | Looks for *quiet fear*, when a known problem goes unspoken. Asks before it alerts wherever the numbers are unclear |
| **Remove quotas and numerical targets** (points 10 and 11) | Looks for *hurry*, when pressure shrinks a check into a formality |
| **Stop depending on inspection** (point 3) | Looks for *compliance theater*, when the checklist is perfect and the work is not |
| **Understand variation** | Compares each team only with its own normal |
| **Knowledge comes from testing a prediction** | Pass marks are written before each study, and every result is kept |

The matching is ours, not Dr. Deming's.

## Our daily cycle: Plan, Do, Study, Act

1. **Plan.** Name the question and the pass mark before the test.
2. **Do.** Run it on invented data.
3. **Study.** Compare the result with the prediction and with the usual range.
4. **Act.** Change one thing, or leave the system alone. Then begin again.

## Where this comes from in our Circle

The Circle has built on two teachers from its early days: Dr. Deming's quality method and the design of the Śrī Yantra.

- **Deming gives the loop in time.** Each day's result returns to shape the next day's plan.
- **The Śrī Yantra gives the shape of the whole.** Every part is read from one centre, and what reaches the outer gates returns to the centre as learning. Our centre is selfless love: does this help someone?

We take the Yantra's design as our guide for building. It does not set any alert or pass mark.

## What the control chart shows

We ran our 16 daily checks 12 times and drew control limits for each one.

![Control chart for a busy season](docs/control-chart-busy-season.svg)

**All 16 checks stayed inside their limits in all 12 runs.** The system is stable, so a score of 14 one day and 12 the next is ordinary variation. We do not celebrate the one or chase the other. Dr. Deming called such reactions tampering.

A stable system improves only when the system itself is changed. The averages tell us where:

| What to improve | Average now | Goal | First step |
|---|---|---|---|
| Asking about drift already present at the start | 45% | 80% or more | A better first question to the owner |
| Noticing updates put off again and again | 76% | 80% or more | A stronger sign for repeated delays |
| Noticing alarms dismissed unread | 81% | 80% or more, every run | The average passes; single runs do not |
| Wrong alerts in a busy season, or with few records | 9.4% each | 10% or fewer, every run | Tell busy from hurried |
| Work "not checked yet" read as "skipped" | 100 of 100 alerted | 10 or fewer | Add a third answer to the record |
| Repeated mistakes | 1 of 100 noticed | 80 or more | Build a measure for them |

## Where the method stops and the evidence begins

Dr. Deming's method is long established in management. It makes our testing sound; it does not make DriftGuard proven. These runs use one program and invented data, so their steadiness is partly built in. A real office will have its own variation and will need its own chart. That is the next study, and it should be run by someone outside our Circle.

*Repeat it: run `validation/daily_scenarios.py` for 25 December 2026 to 5 January 2027 (the dates only choose the data), then `validation/control_chart.py` on the 12 outputs.*

**Sources:** W. Edwards Deming, *Out of the Crisis*; The W. Edwards Deming Institute, [14 Points](https://deming.org/explore/fourteen-points/).
