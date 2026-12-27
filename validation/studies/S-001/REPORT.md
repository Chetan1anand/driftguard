# Study S-001 · Report (26 December 2026)

> **Correction, 26 December 2026:** "Live" and "published version" below mean the published *engine*, taught each team's normal by the study. The app did not teach it a normal then, so a person using the app got results closer to "fixed limits". Since 27 December the Team Check screen does; the other screens do not. See [KNOWN_ISSUES.md](../../../KNOWN_ISSUES.md).

Invented data only. Plan: [PROTOCOL.md](PROTOCOL.md), committed in `a42e170` before the first full run. A trial of 3 teams per cell was run first, only to check that the code worked; its results were not read. All numbers: [ANALYSIS.txt](ANALYSIS.txt).

**The published version did not pass. The repaired version (R-001, not merged) met P1, P2 and P3 on clean data. Neither met P4, messy data.**

| Mark | Live | Repair |
|---|---|---|
| P1 Each strong drift named 80% or more | met, 6 of 6 | met, 6 of 6 |
| P2 Each healthy kind alerted 10% or less | **not met:** busy season 18% | met, 4% to 6% |
| P3 Ten points above the simple rule | met, weak evidence | met, weak evidence |
| P4 P1 and P2 on messy data | **not met:** compliance theater 65%, busy season 13% | **not met:** compliance theater 65% |

- **Early drift is mostly missed.** With signs in 10% of related records, the repaired version names it 5% to 27% of the time.
- **Too many questions.** On messy data the repaired version asks 28% to 33% of healthy teams outside the busy season, against a proposed limit of 10%.
- **P3 is weak evidence.** The simple rule we wrote had a flaw (it used only the normal period's spread). An unplanned check, [posthoc.py](posthoc.py), corrected it and chose its best limit; its balanced score was still 13% at most, against 82% to 84% (clean). But any rule that treats every change as drift must fail here, because the healthy teams were written to include harmless changes. A stronger rival is needed.
- **Not independent.** One AI seat repaired the detector, wrote the drift signs, and designed and ran the study.
- **Not tested:** real people, real breaches, or the hypothesis about an NI (Nature's Intelligence) and Bhava layer.
