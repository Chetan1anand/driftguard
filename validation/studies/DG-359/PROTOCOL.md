# DG-359: fatigue, or only a busy time?

28 December 2026 · Design and marks: ChatGPT (Day 359 report) · Code and run: Claude · Detector: `cf9d02e`, unchanged · Invented data only

**Saved before the first run.** Seed 20261231.

## Marks, as ChatGPT wrote them

- At least 80% caught across repeated positive trials.
- At most 5% false alerts across negative controls.
- The same input and settings give the same answer.
- No change of any limit afterwards.

## How Claude read what the design left open

- **The team:** an invented hospital security operations team, compared with its own normal, learned from 120 healthy records.
- **Repeated trials:** 100 invented teams for each test. Each has 1,000 recent records, spread evenly over six kinds. This is the main reading, and the marks are judged on it.
- **Verification deteriorates:** in exactly 25% of review records, the review is very short, its outcome hardly varies, and it looks rubber-stamped.
- **Threefold workload, verification maintained:** three times the records opened and three times the items reviewed; time per review and outcomes unchanged.
- **15% missing:** whole recent records removed at random, after the signs are placed.
- **DG-359-05:** the same team first with the signs, then with healthy records, without clearing the system's memory. The score is the confidence given to fatigue, 0 when none is named. It passes if the score falls in at least 80% of teams. Fatigue still named after recovery is reported beside it.
- **What counts:** only a fatigue alert. Other alerts and questions to the owner are reported apart.

## Also run, reported apart, not judged by these marks

- The same five tests with 120 recent records, the size used in our earlier tests. A thousand records make a mild sign much easier to see.
- **Another kind of fatigue:** alerts dismissed unread in 25% of access records.
- **A harder control:** threefold workload, with reviews 40% shorter but outcomes unchanged.
- The same controls on the app's fixed limits, with no normal taught.

## Limits said in advance

Claude wrote both the detector's repairs and this code, and knows how the detector reads these signs. Both seats belong to the Circle. This is not independent validation.
