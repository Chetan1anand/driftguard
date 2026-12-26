# Known Issues

What we know is wrong, so that no one relies on it by mistake.

## Alerts are not reliable yet

Found on 25 December 2026 by our own test on invented data (Claude). An engineer's review is still needed.

**Repaired**

- **Only 2 of 29 facts reached the detectors.** Overconfidence, hurry, quiet fear and hoarding could not be detected from ordinary records.
- **More records meant a higher score.** Busy healthy teams were marked Critical.
- **Missing values were read as zero,** which looked like drift.
- **A team with no incidents was read as hiding them.**

**Still open** (version 0.2, each team compared with its own normal; ranges are from 12 runs on invented data, 26 December 2026)

- **Busy seasons look like fatigue** in 33% to 48% of healthy teams.
- **A large rise in records opened by someone with proper access is almost always missed:** 3% to 11% caught. This matters most for electronic record systems.
- **Too few records:** it guesses instead of saying "not enough records". Healthy teams are wrongly alerted 3% to 17% of the time.
- **Dismissed alarms and postponed updates** are missed too often: 66% to 84% and 68% to 83% caught, against a pass mark of 80%.
- **Records opened outside the role** are caught 79% to 91% of the time, so this check sometimes falls just short.
- **Drift already present when normal is learned** is raised with the owner 39% to 48% of the time.
- **Without a learned normal, fixed limits apply.** Busy record systems and help desks are then always flagged.
- **A team's normal is kept in memory only** and cannot yet be set from the app.

Full results: [validation/RESULTS.md](validation/RESULTS.md).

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
