# Known Issues

What we know is wrong, so that no one relies on it by mistake.

## The AI Breach page scores individual people

Found on 28 December 2026 by reading and running the code (Claude). **Switched off on 29 December 2026. Not yet reviewed by a human engineer.**

DriftGuard's first rule is that no individual is profiled. The six-drift checks and Team Check work at the level of a team. The older **AI Breach** part of the app did not:

- It kept a running risk score for each `actor_id`, which can be a person. We sent it an invented email address, and it stored that address as given, scored it and flagged it.
- We could read that score, and its history, **without signing in**. Sending events and calling the release of a quarantined user also needed no sign-in.
- Whoever approved or rejected an alert stated their own role, and nothing checked it.
- Its browser collector labels each user as a person unless told otherwise.

**What we did:** DriftGuard reads teams, not people. Every AI Breach route and the browser collector now refuse to answer, store nothing, and say that this does not mean all is well. The page shows only a notice. No setting turns them back on, and a test fails if any of them answers again.

**Still open:**

- The old code is still here, switched off, so an engineer can review it. It should then be removed or limited to software agents, with sign-in.
- Scores stored before the switch-off are not deleted by this change. Anyone who ran the app with real people should look in `backend/data/` and delete the audit, quarantine, approvals and classifier files.
- Other copies, including the original project's site, are not changed by this.

## "Breach probability" is not a probability

Found on 28 December 2026 by reading the code (Claude). **Not repaired.**

- The score comes from weights and starting values typed into the code. We found no test of it against real breaches.
- The "confidence interval" is 0.15 divided by the square root of the number of alerts. It is not a statistical 95% interval.
- The starting values differ tenfold from the archived plan: healthcare is 32% a year in the code and 3.2% in the plan.

Read it only as an experimental score.

## An entry left out of healthy records can hide a mild sign

Found on 28 December 2026 by [test DG-359](validation/studies/DG-359/REPORT.md) (Claude). **Not repaired.**

When earlier records never mention whether an alert was dismissed, alerts dismissed in 25% of access records are not noticed. When they say "not dismissed", they are. Both on invented data. Other entries may behave the same way.

## Business measures are only partly built

We treat healthcare as a business, so the clinical signs were retired on 29 December 2026. The first business measure, skipped checks, passed [our own test](validation/studies/BM-001/REPORT.md) but has not faced hidden cases from another seat. It misses most mild rises in a small office. Bank details changed without a call-back, warnings overridden without a check, late reports and checklists without evidence are proposed and **not yet built or tested**.

**A healthy team can still be alerted for one unusual day.** Found on 29 December 2026 by [study FC-360](validation/studies/FC-360/REPORT.md) (situations from other seats, test by Claude). **Not repaired.**

- When a team checks its work in batches, items still waiting look like items that were skipped: 100 of 100 healthy teams were alerted. A record needs a third answer, "not checked yet".
- When an outside system changed and a small team worked around it for one day, 13 of 100 healthy teams were alerted. Our limit is 10.

**Repeated mistakes are not seen.** Found on 30 December 2026 by [study FC-361](validation/studies/FC-361/REPORT.md) (situation from other seats, test by Claude). **Not repaired.** When duplicate, uncorrected approvals rose from 2% to 30%, 99 of 100 teams brought neither an alert nor a question. DriftGuard has no measure for this. Its silence does not mean the work is sound.

In a very small team, even team numbers can point to one person. DriftGuard does not yet guard against this.

## Only Team Check uses a team's own normal

Found on 26 December 2026 (Claude). **Partly repaired** on 27 December 2026.

The app used fixed limits for everyone. Through its batch upload route it wrongly alerted **85 of 100 healthy invented teams in ordinary weeks and 94 of 100 in a busy season**.

A new screen, **Team Check**, now lets an owner teach one team's normal and compare recent records with it. Tested through the app on 200 invented teams per line: 6% wrongly alerted in ordinary weeks, 9% in a busy season, 9.5% with new staff. The mark is 10%, so the last two were met narrowly. ([record](validation/repair_shop/R-002.md))

**Still open**

- For a team whose normal has not been taught, every other screen, webhook and scan still uses fixed limits.
- Records must name their own kind (`signal_type`). Ordinary logs are not translated.
- No person who runs a team has used the screen yet.

## Early drift is still often missed

Found on 27 December 2026 by a [hard test ChatGPT designed](validation/studies/chatgpt-tests/REPORT.md). **Partly repaired** the same day ([record](validation/repair_shop/R-003.md)).

- **Repaired:** with complete records, quiet fear in 20% of related records, and compliance theater in 20% or 25%, were caught 0% of the time. Now 100%, on invented data.
- **ChatGPT's whole test is still failed:** 225 of 324 drift conditions pass in Claude's repeat, against 127 before. In the four stages ChatGPT has run itself, 49 of 76 marks pass, against 29. Overconfidence and hoarding did not improve.
- **Healthy busy teams are alerted slightly more often:** 5.4% on average in that test, against 4.7% before, and up to 10%. The owner of every one is asked a question.
- **Real false alerts could be higher.** Our invented healthy teams almost never show signs of quiet fear or compliance theater. Real offices may show them often.
- A normal taught before this repair must be taught again to benefit.

## The latest repair has not been tested by anyone outside the Circle

Repair R-001 (records opened) was given three sets of hidden cases from other AI seats and failed each: 5 of 10, 5 of 10 and 3 of 7. It was changed after each set. It now handles those cases, except three that it answers with a question where the case asked for an alert. That is not proof, because the author had read them. A fresh set was asked for on 27 December and none came. ([record](validation/repair_shop/R-001.md))

It was made live without that test because the version before it was clearly worse. If you can write a few cases, please do.

## Alerts are not reliable yet

Found on 25 December 2026 by our own test on invented data (Claude). An engineer's review is still needed.

**Repaired**

- **Only 2 of 29 facts reached the detectors.** Overconfidence, hurry, quiet fear and hoarding could not be detected from ordinary records.
- **More records meant a higher score.** Busy healthy teams were marked Critical.
- **Missing values were read as zero,** which looked like drift.
- **A team with no incidents was read as hiding them.**

**Still open** (each team compared with its own normal; ranges are from 12 runs on invented data, repeated on 29 December 2026)

- **Busy seasons** are still sometimes read as drift: 3% to 17% of healthy teams wrongly alerted (before the repair, 33% to 48%). The owner is asked almost every time.
- **Someone with proper access opening three to four times the usual** leads to a question, not an alert. The numbers cannot tell honest extra work from snooping, so the owner must take the question seriously. Only extreme openings raise an alert.
- **Few records:** a holiday shutdown is wrongly alerted 3% to 16% of the time.
- **Dismissed alarms and postponed updates** are missed too often: 71% to 88% and 68% to 83% caught, against a pass mark of 80%.
- **Drift already present when normal is learned** is raised with the owner only 37% to 50% of the time.
- **Early drift and messy data** remain weak; see above.

Full results: [validation/RESULTS.md](validation/RESULTS.md).

## Privacy promises not yet kept by the code

Found on 26 December 2026 by reading and testing the code (Claude). An engineer's review is still needed. Earlier wording promised more than the code does; the wording is now corrected. **None of the three is repaired.**

1. **Identifiers are pseudonymized, not anonymized.** Known identifier fields, such as `username`, are replaced by a plain SHA-256 hash, cut to 12 characters, with no secret key. Anyone with a list of names can hash the list and match it. In our test, a made-up list of three names was enough to find the right one.
2. **Retention is configured, not enforced.** The setting refuses more than 180 days, but we found no code that deletes old data. Stored copies and backups are not covered either.
3. **Audit protection is at the application level, not tamper-proof.** The app's database layer refuses to change or delete an audit record, but someone with direct access to the database could do both. Also, the audit log shown on the Governance page is held in memory: we found nothing that saves it to that database, so it would be lost when the app restarts.

**Before we promise more**

- No maximum retention period is promised until deletion is built and tested on live data, stored copies and backups.
- Identifiers need a keyed method, with the key kept apart from the data. Even then, they are pseudonymized.
- Audit entries need to be saved, and their protection tested against someone with database access.

Use invented data only until these are repaired and reviewed.

## Real SIEM connections are switched off

Found on 24 December 2026 by a static review (ChatGPT). The first three were then reproduced for Splunk against a pretend server (Claude). An engineer's review is still needed.

**Reproduced for Splunk; the same code pattern is in the Sentinel and CloudTrail connectors**

1. **Real events are dropped.** The connectors build `RawSignal(raw_data=...)`, but the model requires `data`. Each event fails and is discarded. Three events sent, none returned. The Epic and Google Workspace connectors use the same field name.
2. **A failed sign-in looks like "nothing found".** `poll()` catches errors and returns an empty list. A rejected Splunk token gave a successful, empty answer.
3. **The user's query and time range are ignored.** They are shown in the answer but never sent.

**Reported by the review, still to be confirmed**

4. Sentinel client ID, secret and tenant are not passed to the connector.
5. CloudTrail may use the default region or credentials found on the server.
6. Some connection settings need lists or true/false, but only text is accepted.
7. Results are cut at 50, and the count does not say so.
8. Signals are called "ingested" when they are only fetched.
9. Clients may be left open after errors.
10. CloudTrail calls block the server while they run.
11. Demo and live answers have different shapes.
12. All failures are described alike, and logs may hold connection details.
13. An empty `host` hides a valid `base_url`.
14. Security: the user chooses the destination address, and no per-account permission check was seen.

## Before switching them on again

- Fix 1 to 3, and test each connector against its real event format.
- Show that bad credentials, refused access and timeouts all give errors, and that "no matches" looks different from failure.
- Settle the security points in 14.
- A human engineer reviews and records the result.
