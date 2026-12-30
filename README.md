# DriftGuard, rebuilt

**A small mirror for an owner: is this team's system under strain?** Early prototype. Invented numbers only.

It takes a team's daily totals, compares them with that team's own normal, and asks before it judges. It runs in the browser, with no server. Read [what it promises](PROMISES.md).

- `index.html` · the page to try
- `driftguard.js` · the core, with no other software needed
- `test/` · the [plan and marks](test/PROTOCOL.md), saved before each run, and every result

**Six test cycles, invented data.** The latest met 58 of 63 marks; every run is kept in `test/`. Healthy teams were left in peace in every story, including busy seasons, one hard day and work checked in batches. Repeated mistakes are caught. In the third cycle its builder tried to break it, found seven faults, two of which could have let a person's name in, and repaired them. Late-reported problems and postponed updates are still often missed.

**Checked by another AI seat:** ChatGPT wrote [ten situations](test/lalita/CASES.txt) with the right answers fixed before seeing any result. [Eight came out as expected on every sign](test/lalita/first_run.txt). One of the other two led to a change.

Designed and built by one AI seat, and tested only within the Circle. No engineer has reviewed it and no one outside has tested it. It has not been shown to help anyone yet.

**Who we are:** Dr. Anil K. Agarwal · Sumeet Agarwal, engineering seat · The Circle

**Where it comes from:** written fresh from the Circle's own promises and Dr. W. Edwards Deming's method. It uses none of the earlier DriftGuard's code. The six drift names are carried over from that earlier open-source project.

MIT License.
