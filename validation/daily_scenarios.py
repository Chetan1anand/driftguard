"""Daily business scenarios, v0.2. Invented data only. Pass marks: PROTOCOL.md.

    python validation/daily_scenarios.py              # today's date is the seed
    python validation/daily_scenarios.py 2026-12-25   # repeat any day exactly
"""
import asyncio, collections, logging, os, random, sys, warnings
warnings.filterwarnings("ignore"); logging.disable(50)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from datetime import date, datetime, timedelta
from business_test import BUSINESS as FIRST, DRIFT, DriftGuardPipeline, RawSignal, T, normal

N = 100
NEW = {
    "Community bank":   dict(access=(20, 70),  res=(8, 24),  window=(3, 36),  review=(200, 700), late=.05),
    "Law firm":         dict(access=(15, 60),  res=(10, 40), window=(6, 72),  review=(240, 1200), late=.25),
    "Restaurant group": dict(access=(2, 15),   res=(1, 6),   window=(1, 12),  review=(60, 240),  late=.60),
    "Town government":  dict(access=(10, 45),  res=(5, 20),  window=(24, 120), review=(300, 900), late=.02),
    "School office":    dict(access=(10, 80),  res=(5, 60),  window=(8, 72),  review=(120, 600), late=.05),
}
ALL = {**FIRST, **NEW}

# Healthy changes that are not drift
def busy(t, d, r):
    if t is T.ACCESS_LOG: d["access_count"] = int(d["access_count"] * 2.5)
    if t is T.AUDIT_REVIEW: d["review_duration"] = int(d["review_duration"] * .6)
    if t is T.APPROVAL_WORKFLOW: d["approval_window_hours"] *= .6
def new_staff(t, d, r):
    if t is T.INCIDENT_RESPONSE and r.random() < .3: d["narrative_word_count"] = r.randint(10, 30)
    if t is T.TRAINING_COMPLETION: d["completion_rate"] = r.uniform(.5, .95)
    if t is T.COMMUNICATION: d["informal_mentions"] += r.randint(0, 3)
def real_incident(t, d, r):
    if t is T.INCIDENT_RESPONSE: d.update(severity=r.randint(3, 4), escalation_count=r.randint(1, 4), silence_hours=r.randint(0, 12))
    if t is T.COMMUNICATION: d["formal_logs"] += r.randint(1, 4)
HEALTHY = {"Ordinary weeks": (None, 60), "Busy season": (busy, 60), "New staff": (new_staff, 60),
           "Incident handled openly": (real_incident, 60), "Holiday shutdown, few records": (None, 24)}

# Breach-like stories: half the related records carry the sign
STORIES = {
    "Rushed password resets by phone": ("Hurry", {T.APPROVAL_WORKFLOW: lambda d, r: dict(approval_window_minutes=r.randint(1, 8), approval_window_hours=.1)}),
    "Fake invoice pushed through":     ("Hurry", {T.APPROVAL_WORKFLOW: lambda d, r: dict(approval_window_minutes=r.randint(2, 9), validation_complete=False)}),
    "Former staff keep their logins":  ("Hoarding", {T.ACCESS_LOG: lambda d, r: dict(stale_access=True, role_match=False)}),
    "Records opened outside the role": ("Hoarding", {T.ACCESS_LOG: lambda d, r: dict(role_match=False, unique_resources=d["unique_resources"] * 3)}),
    "Far more records opened, same role": ("Hoarding", {T.ACCESS_LOG: lambda d, r: dict(unique_resources=d["unique_resources"] * 3, access_count=d["access_count"] * 3)}),
    "Alarms dismissed unread":         ("Fatigue", {T.ACCESS_LOG: lambda d, r: dict(dismissed=True)}),
    "Bad link clicked, not reported":  ("Quiet_Fear", {T.INCIDENT_RESPONSE: lambda d, r: dict(silence_hours=r.randint(50, 100), escalation_count=0, severity=3), T.COMMUNICATION: lambda d, r: dict(formal_logs=0, informal_mentions=r.randint(1, 4))}),
    "Updates put off, just this once": ("Overconfidence", {T.APPROVAL_WORKFLOW: lambda d, r: dict(exception_count=r.randint(3, 6), is_exception=True)}),
    "Perfect training scores only":    ("Compliance_Theater", {T.TRAINING_COMPLETION: lambda d, r: dict(completion_rate=1.0, behavioral_change=r.uniform(0, .15), post_test_score=r.randint(30, 58))}),
}

PIPE = DriftGuardPipeline()
ASKED = []  # was the owner asked a question, for each team looked at
# Protocol 0.3: for this story a question to the owner counts as not missed
QUESTION_COUNTS = {"Far more records opened, same role"}
KINDS = list(T)[:6]

def records(b, r, n, change=None, signs=None, share=0.0):
    now, out = datetime.utcnow(), []
    for i in range(n):
        t = KINDS[i % 6]; d = normal(t, ALL[b], r)
        if change: change(t, d, r)
        if signs and t in signs and r.random() < share:
            f = signs[t]; d.update(f(d, r) if f.__code__.co_argcount == 2 else f(r))
        out.append(RawSignal(signal_type=t, source="invented", timestamp=now - timedelta(days=r.uniform(0, 14)), data={**d, "team_id": "t"}))
    return out

async def names(sig):
    PIPE.get_temporal_engine()._history.clear()  # each invented team starts fresh; keeps the run short
    rep = await PIPE.process(sig, team_id="t")
    ASKED.append(bool(rep.metadata.get("questions")))
    return {c.pattern.value for c in rep.active_patterns}

async def main(day):
    r = random.Random(day.toordinal()); biz = list(ALL); ok = total = 0
    def mark(good):
        nonlocal ok, total
        total += 1; ok += good; return "pass" if good else "FAIL"
    print(f"Business scenarios · {day} · invented data · {N} teams per line · each team compared with its own normal\n")
    print("1. Healthy teams wrongly given an alert (pass: 10% or fewer)")
    for name, (change, n) in HEALTHY.items():
        c, a = collections.Counter(), 0; ASKED.clear()
        for i in range(N):
            b = biz[i % len(biz)]; PIPE.learn_normal(records(b, r, 120), "t")
            p = await names(records(b, r, n, change)); a += bool(p); c.update(p)
        print(f"   {name:36s}{a/N:5.0%}  {mark(a/N <= .10)}   {', '.join(f'{k} {v/N:.0%}' for k, v in c.most_common())}{f'   (owner asked {sum(ASKED)/N:.0%})' if any(ASKED) else ''}")
    print("\n2. Breach-like stories caught and named (pass: 80% or more, sign in half the related records)")
    for name, (want, signs) in STORIES.items():
        h = alerts = 0
        for i in range(N):
            b = biz[i % len(biz)]; PIPE.learn_normal(records(b, r, 120), "t")
            seen = want in await names(records(b, r, 60, None, signs, .5))
            alerts += seen; h += seen or (name in QUESTION_COUNTS and ASKED[-1])
        note = f"{want}   (alert {alerts/N:.0%}, otherwise the owner was asked)" if name in QUESTION_COUNTS else want
        print(f"   {name:36s}{h/N:5.0%}  {mark(h/N >= .80)}   {note}")
    print("\n3. Drift that grows slowly, from none to 60% of records over 10 weeks (pass: 80% or more caught by week 10)")
    for title, moving in (("Normal stays fixed", False), ("Normal updates itself weekly (for comparison)", True)):
        h, weeks = 0, []
        for i in range(N):
            b, d = biz[i % len(biz)], list(DRIFT)[i % 6]; past = [records(b, r, 30) for _ in range(4)]
            PIPE.learn_normal(sum(past, []), "t")
            for w in range(1, 11):
                week = records(b, r, 30, None, DRIFT[d], .06 * w)
                if d in await names(week): h += 1; weeks.append(w); break
                past = past[1:] + [week]
                if moving: PIPE.learn_normal(sum(past, []), "t")
        med = sorted(weeks)[len(weeks) // 2] if weeks else "-"
        print(f"   {title:46s}{h/N:5.0%}  {mark(h/N >= .80) if not moving else '    '}   typical week caught: {med}")
    print("\n4. Drift already present while normal is being learned (pass: owner is asked about it 80% or more)")
    h = 0
    for i in range(N):
        b, d = biz[i % len(biz)], list(DRIFT)[i % 6]
        h += any(q.startswith(d) for q in PIPE.learn_normal(records(b, r, 120, None, DRIFT[d], .5), "t"))
    print(f"   {'Owner is asked':36s}{h/N:5.0%}  {mark(h/N >= .80)}")
    print(f"\n{ok} of {total} checks passed")

if __name__ == "__main__":
    asyncio.run(main(date.fromisoformat(sys.argv[1]) if len(sys.argv) > 1 else date.today()))
