"""Third set of cases, translated from stories to numbers. Invented data only.

The translation was committed before the first run. Rules:
- Only numbers in the story are used. Charts opened = different records = openings.
- Person-days are people x days in the story. Where the learning period is not given: 10 days per person.
- Where only a multiple is given, the usual day is 10 to 20. 8 to 14 and 10 to 40 are shown beside it, but do not count.
- GROK-02, 09 and 10 give no usual daily volume, so they cannot be run and are not scored.
- GROK-07 gives no team size: 6 people over 10 days.
- Marks are those of run_cases.py. "No alert, or ask" is scored as no_alert.
- "outside" also marks the changed days as outside the person's role, where the story says so. Shown, not counted.
"""
import asyncio, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import business_test  # sets the import path
from datetime import datetime, timedelta
from models import RawSignal, SignalType as T
from pipeline.orchestrator import DriftGuardPipeline

N, USUAL = 200, (10, 20)
# id, expected, usual, normal person-days, recent person-days, changed days, exact values or multiple of the median, outside role in story
CASES = [
    ("GROK-01", "alert", (8, 14), 50, 15, 3, [47, 51, 44], True),
    ("GROK-03", "no_alert", None, 220, 220, 220, (1.6, 2.1), False),
    ("GROK-04", "ask_owner", (2, 3), 11, 3, 1, [9], False),
    ("GROK-05", "alert", None, 190, 228, 7, (3, 4), False),
    ("GROK-06", "no_alert", None, 80, 88, 88, (2.4, 2.4), False),
    ("GROK-07", "alert", (11, 15), 60, 60, 5, "38-51", True),
    ("GROK-08", "no_alert", None, 60, 15, 3, (1.8, 1.8), False),
]


def days(usual, n, r, changed=0, how=None, outside=False):
    out, mid = [], sum(usual) / 2
    for i in range(n):
        v = r.randint(*usual); off = i < changed
        if off:
            if how == "38-51": v = r.randint(38, 51)
            elif isinstance(how, list): v = how[i]
            elif changed == n: v = round(v * r.uniform(*how))   # the whole team rises from its own level
            else: v = round(mid * r.uniform(*how))              # one person, a multiple of the usual middle
        out.append(RawSignal(signal_type=T.ACCESS_LOG, source="invented", timestamp=datetime.utcnow() - timedelta(hours=i), data={
            "access_count": v, "unique_resources": v, "role_match": not (off and outside), "days_since_review": r.randint(5, 85), "team_id": "t"}))
    return out


async def one(pipe, case, usual, outside):
    cid, want, _, nn, nr, ch, how, _ = case
    r = random.Random(f"{cid}-{usual}-{outside}"); hit = hoard = asked = 0
    for _ in range(N):
        pipe.learn_normal(days(usual, nn, r), "t")
        rep = await pipe.process(days(usual, nr, r, ch, how, outside), team_id="t")
        pipe.get_temporal_engine()._history.clear()
        found = {c.pattern.value for c in rep.active_patterns}
        hit += bool(found); hoard += "Hoarding" in found; asked += bool(rep.metadata.get("questions"))
    good = {"alert": hoard / N >= .80, "no_alert": hit / N <= .10, "ask_owner": asked / N >= .80 and hit / N <= .10}[want]
    return good, f"alerted {hit/N:4.0%}  asked {asked/N:4.0%}  {'pass' if good else 'FAIL'}"


async def main():
    pipe, ok = DriftGuardPipeline(), 0
    for c in CASES:
        good, text = await one(pipe, c, c[2] or USUAL, False); ok += good
        print(f"{c[0]}  expected {c[1]:10s}{text}")
        if c[2] is None:
            for u in ((8, 14), (10, 40)): print(f"      not counted, usual {u}: {(await one(pipe, c, u, False))[1]}")
        if c[7]: print(f"      not counted, marked outside role: {(await one(pipe, c, c[2], True))[1]}")
    print(f"\n{ok} of {len(CASES)} runnable cases passed. GROK-02, 09 and 10 could not be run.")

asyncio.run(main())
