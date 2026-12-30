"""FC-361. Invented data only. See PROTOCOL.md.   python run.py [OUT.csv]"""
import sys, os, random, csv, asyncio
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../.."))
from business_test import DRIFT, DriftGuardPipeline, RawSignal, T, normal
from datetime import datetime, timedelta

BILLING = dict(access=(30, 90), res=(10, 30), window=(4, 24), review=(120, 600), late=.05)
START, KINDS, TEAMS = datetime(2026, 12, 14), list(T)[:6], 100


def busy_day(t, d, r):
    if t is T.ACCESS_LOG: d["access_count"] = int(d["access_count"] * 2.5)
    if t is T.AUDIT_REVIEW: d["review_duration"] = int(d["review_duration"] * .6)
    if t is T.APPROVAL_WORKFLOW: d["approval_window_hours"] *= .6


def more(by):
    def f(t, d, r):
        if t is T.ACCESS_LOG: d["access_count"] = int(d["access_count"] * by)
    return f


def strain(t, d, r):
    if t in DRIFT["Fatigue"] and r.random() < .5: d.update(DRIFT["Fatigue"][t](r))


def records(r, n, change=None, days=None, mistakes=.02):
    out = []
    for i in range(n):
        day, t = i * 10 // n, KINDS[i % 6]; d = normal(t, BILLING, r)
        if t is T.APPROVAL_WORKFLOW:
            wrong = r.random() < mistakes; d.update(duplicate_submission=wrong, correction_open=wrong)
        if change and (days is None or day in days): change(t, d, r)
        out.append(RawSignal(signal_type=t, source="invented", timestamp=START + timedelta(days=day, hours=9), data={**d, "team_id": "t"}))
    return out


STORIES = {"Quiet 1 month-end": dict(change=more(1.2)), "Quiet 2 one busy day": dict(change=busy_day, days={4}),
           "Quiet 3 planned catch-up": dict(change=more(2)), "Speak 1 lasting strain": dict(change=strain), "Speak 2 repeated mistakes": dict(mistakes=.3)}


async def main():
    table = []
    for story, how in STORIES.items():
        alert = fatigue = asked = either = 0
        for i in range(TEAMS):
            r = random.Random(f"FC-361-{story}-{i}"); p = DriftGuardPipeline(); p.learn_normal(records(r, 120), "t")
            rep = await p.process(records(r, 60, **how), team_id="t")
            names = {c.pattern.value for c in rep.active_patterns}; q = bool(rep.metadata.get("questions"))
            alert += bool(names); fatigue += "Fatigue" in names; asked += q; either += bool(names) or q
        table.append([story, alert, fatigue, asked, either]); print(*table[-1], sep=" | ", flush=True)
    if len(sys.argv) > 1:
        w = csv.writer(open(sys.argv[1], "w", newline=""), lineterminator="\n")
        w.writerow(["story", "any_alert_of_100", "fatigue_named_of_100", "owner_asked_of_100", "alert_or_question_of_100"]); w.writerows(table)
if __name__ == "__main__": asyncio.run(main())
