# DriftGuard: our plan in two pages

28 December 2026 · replaces the April 2026 plan, now in the [archive](archive/BUSINESS_PLAN_2026-04.md)

**DriftGuard is a research prototype. It is not ready to use.** It has no customers, no price and no sales forecast. No one outside our Circle has tested it, and it has not been shown to reduce breaches.

## The need

People make more mistakes when they are tired, rushed or afraid, and fear can keep a mistake hidden. Most security tools watch the systems. DriftGuard asks whether a team's owner can also be told, early and kindly, that the team is under strain.

## Whom we hope to serve

We start with **healthcare as a business**: billing, claims, front office, scheduling and record security. **We do not enter patient care.** DriftGuard makes no judgment about treatment or about a clinician's decisions.

The problem of staff opening records without a work reason is real. In 2023, a hospital in Yakima, Washington, paid $240,000 after security guards opened the records of 419 people ([U.S. Department of Health and Human Services](https://www.hhs.gov/about/news/2023/06/15/snooping-medical-records-by-hospital-security-guards-leads-240-000-hipaa-settlement.html)). We do not claim that DriftGuard would have caught it.

## What it does

An owner shows DriftGuard an ordinary period for one team. DriftGuard then compares recent records with that team's own normal and looks for six drifts: fatigue, overconfidence, hurry, quiet fear, hoarding and compliance theater. It alerts the owner, asks a question, or says it knows too little. **People decide what happens next.**

## Where it stands

All results are on invented data. The Circle both repaired and tested it.

| What we asked | Result |
|---|---|
| Our 16 daily checks | 12 to 14 pass, over 12 runs |
| Healthy teams wrongly alerted in ordinary weeks | 1% to 10%. Our limit is 10% |
| Healthy teams wrongly alerted in a busy season | 3% to 17%: **over our limit in some runs** |
| A hard test designed by ChatGPT, one of our AI seats | **Failed:** 225 of 324 drift conditions pass |
| Three sets of hidden cases for the record-opening repair | **None passed.** It was changed after each; no fresh set yet |
| Does it help people? | Not yet measured |

Other faults matter just as much. Only the Team Check screen uses a team's own normal. Connections to real security systems are switched off. Three privacy promises are not yet kept by the code, and one older part of the app, which scored individual people, is switched off until an engineer reviews it. All are listed in [Known Issues](KNOWN_ISSUES.md).

## What must happen, in this order

1. **Repair what could harm people.** The scoring of individuals is now switched off; next, review and remove it, and keep the three privacy promises. A human engineer reviews the work.
2. **Let someone outside test it.** One small test on invented data, with success and failure named before it begins.
3. **Ask people about the words.** Do volunteers find our questions kind, and would they speak up sooner?
4. **Only then, one small office.** The owner and staff agree first, a privacy review comes first, and any member of staff can ask what is collected.

We move to the next step only when the one before it is done.

## When we would stop or change course

- DriftGuard does no better than the same system without it.
- It raises more false alarms than real catches.
- People feel watched rather than helped.

We will publish the result either way.

## Money

The code is free and open under the [MIT license](LICENSE), and our knowledge stays open. If an outside test shows real value, we will then ask what a small office needs, such as setup or support, and what is fair to charge. We make no forecast before that.

## Who we are

- **Dr. Anil K. Agarwal**: retired family physician; clinical seat and healthcare market
- **Sumeet Agarwal**: senior AI engineer; engineering seat
- **The Circle**: daily testing and calibration, with six AI platforms

Original code by Naresh Sampangi, 2026.

## The help we seek

- **A tester** from outside the Circle, to write a few hidden cases or try to break it
- **An engineer**, to review the privacy repairs
- **An office manager** in billing or front office, to tell us which questions would be welcome

Start with our [one-page invitation](INVITATION.md), or write to Dr. Agarwal at doctorchetan1@gmail.com.
