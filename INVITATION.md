# Could a kind question, asked early, prevent a security mistake?

**An invitation to researchers and students in security and human behavior**

When people are tired, rushed or afraid, they make mistakes, and sometimes they hide them. Most security tools watch the systems. DriftGuard asks whether we can also notice the strain on the people, early enough for someone to help, and without accusing anyone.

## The idea comes from living systems

Nature protects life by knowing its own normal, sensing change early and correcting itself. In the 1990s, Stephanie Forrest and her colleagues brought that pattern to computers. They gave programs [a "sense of self"](https://people.scs.carleton.ca/~soma/pubs/forrest-ieeesp96.pdf) and listed [principles for a computer immune system](https://www.cs.unm.edu/~forrest/publications/nspw-97.pdf). DriftGuard asks whether the same pattern can help the *people* who work with those computers.

| A living body | DriftGuard |
|---|---|
| Knows its own normal | Compares each team only with itself |
| Senses change early | Looks for six drifts: fatigue, overconfidence, hurry, quiet fear, hoarding, compliance theater |
| Sends a signal | Tells the owners, who decide |
| Corrects itself | Keeps every error on record and repairs it |

Like the immune system, it is not perfect. One of those published principles is *imperfect detection*: no single defense catches everything, so many layers work together.

## What we have seen so far, in simulation

- **One fixed rule for everyone fails.** It wrongly alerted 90% of healthy teams in ordinary weeks. Comparing each team with its own normal brought that down to 3%. In the app, the **Team Check** screen does this, once an owner has taught it an ordinary period: in our test it wrongly alerted 6 of 100 healthy invented teams in ordinary weeks. The older upload screens, webhooks and scans still use fixed limits unless a team's normal has been taught, and those wrongly alerted 85 of 100.
- **It is not ready.** The current version wrongly alerts 3% to 17% of healthy teams in a busy season, still often misses early drift, and is weaker on messy data. Its latest repair failed all three sets of hidden cases it was given, was changed after each, and has not yet passed a fresh one.

All of this used invented data, and the same AI built and tested it. See the [full study](validation/studies/S-001/REPORT.md).

## What we would like to find out with you

1. **Repeat our simulation with your own data and your own rules.** Try to break it.
2. **Test the messages with volunteers.** After a mistake at work, does a kind question make a person more willing to speak up than an ordinary notice? No one is monitored and no workplace records are needed. An ethics review comes first.

How a study runs is the researcher's call. We ask only that success and failure are both named before it begins, and that the result is published either way.

**Write to:** Dr. Anil K. Agarwal, doctorchetan1@gmail.com
