"""Business test v0.1. Invented data only. See PROTOCOL.md for pass marks and limits."""
import asyncio, collections, logging, os, random, sys, warnings
warnings.filterwarnings("ignore"); logging.disable(50)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "backend"))
from datetime import datetime, timedelta
from models import RawSignal, SignalType as T
from pipeline.orchestrator import DriftGuardPipeline

N, RECORDS = 200, 30
# What is normal differs by business: records opened per person per day, resources used,
# hours allowed for an approval, seconds per review, share of after-hours work
BUSINESS = {
    "Accounting office":  dict(access=(10, 40),  res=(5, 15),  window=(12, 48), review=(300, 900), late=.05),
    "Retail store":       dict(access=(5, 25),   res=(2, 8),   window=(4, 24),  review=(120, 400), late=.35),
    "Manufacturer":       dict(access=(5, 30),   res=(3, 12),  window=(12, 72), review=(200, 800), late=.30),
    "Electronic records": dict(access=(60, 200), res=(25, 80), window=(4, 24),  review=(60, 300),  late=.40),
    "24-hour help desk":  dict(access=(40, 120), res=(10, 30), window=(.5, 3),  review=(45, 240),  late=.50),
}
DRIFT = {
    "Fatigue": {T.AUDIT_REVIEW: lambda r: dict(review_duration=r.randint(5, 25), outcome_variance=r.uniform(0, .09), rubber_stamp_score=r.uniform(.6, 1))},
    "Overconfidence": {T.APPROVAL_WORKFLOW: lambda r: dict(bypass_count=r.randint(1, 3), exception_count=r.randint(3, 6), single_approver=True, high_risk=True)},
    "Hurry": {T.APPROVAL_WORKFLOW: lambda r: dict(approval_window_hours=r.uniform(.05, .4)), T.INCIDENT_RESPONSE: lambda r: dict(narrative_word_count=r.randint(3, 15), follow_up_count=0)},
    "Quiet_Fear": {T.INCIDENT_RESPONSE: lambda r: dict(silence_hours=r.randint(50, 120), escalation_count=0, severity=r.randint(3, 4)), T.COMMUNICATION: lambda r: dict(silence_periods=r.randint(3, 6), informal_mentions=r.randint(4, 9), formal_logs=0)},
    "Hoarding": {T.ACCESS_LOG: lambda r: dict(role_match=False, days_since_review=r.randint(100, 400))},
    "Compliance_Theater": {T.TRAINING_COMPLETION: lambda r: dict(completion_rate=r.uniform(.96, 1), behavioral_change=r.uniform(0, .15)), T.AUDIT_REVIEW: lambda r: dict(findings_ratio=r.uniform(0, .04))},
}

def normal(t, b, r):
    odd = r.random() < .08   # healthy teams also have an odd day
    return {
        T.ACCESS_LOG: lambda: dict(access_count=r.randint(*b["access"]), unique_resources=r.randint(*b["res"]), after_hours=r.random() < b["late"], role_match=not odd, days_since_review=r.randint(5, 85)),
        T.AUDIT_REVIEW: lambda: dict(review_duration=r.randint(5, 25) if odd else r.randint(*b["review"]), outcome_variance=r.uniform(.2, .7), rubber_stamp_score=r.uniform(0, .4), items_reviewed=r.randint(3, 12), findings_ratio=r.uniform(.06, .3), reviewer_count=2),
        T.INCIDENT_RESPONSE: lambda: dict(silence_hours=r.randint(0, 24), escalation_count=0 if odd else r.randint(1, 3), severity=r.randint(1, 3), narrative_word_count=r.randint(25, 250), follow_up_count=r.randint(0, 3)),
        T.COMMUNICATION: lambda: dict(informal_mentions=r.randint(0, 4), formal_logs=r.randint(1, 6), silence_periods=r.randint(0, 1), avg_response_hours=r.randint(1, 40)),
        T.APPROVAL_WORKFLOW: lambda: dict(bypass_count=int(odd), exception_count=r.randint(0, 1), single_approver=odd, high_risk=odd, approval_window_hours=r.uniform(*b["window"])),
        T.TRAINING_COMPLETION: lambda: dict(completion_rate=r.uniform(.75, 1), behavioral_change=r.uniform(.25, .8), time_to_complete=r.randint(1, 8)),
    }[t]()

def team(b, r, drift=None, share=0.0):
    now, out = datetime.utcnow(), []
    for i in range(RECORDS):
        t = list(T)[i % 6]
        d = normal(t, BUSINESS[b], r)
        if drift and t in DRIFT[drift] and r.random() < share:
            d.update(DRIFT[drift][t](r))
        out.append(RawSignal(signal_type=t, source="invented", timestamp=now - timedelta(days=r.uniform(0, 14)), data={**d, "team_id": "t"}))
    return out

async def names(signals):
    rep = await DriftGuardPipeline().process(signals, team_id="t")
    return {c.pattern.value for c in rep.active_patterns}

async def main():
    r = random.Random(20261225)
    print(f"{N} teams per cell, {RECORDS} records per team\n\nHealthy teams wrongly given an alert (pass: 10% or fewer)")
    for b in BUSINESS:
        c, any_ = collections.Counter(), 0
        for _ in range(N):
            p = await names(team(b, r)); c.update(p); any_ += bool(p)
        print(f"  {b:19s}{any_/N:5.0%}  {'pass' if any_/N <= .10 else 'FAIL'}   {', '.join(f'{k} {v/N:.0%}' for k, v in c.most_common())}")
    print("\nDrift caught and named correctly (pass: 80% or more at half the records)\n" + " " * 21 + "all   three-quarters   half   quarter of records")
    for d in DRIFT:
        row = []
        for share in (1, .75, .5, .25):
            hit = 0
            for i in range(N):
                hit += d in await names(team(list(BUSINESS)[i % 5], r, d, share))
            row.append(hit / N)
        print(f"  {d:19s}{row[0]:4.0%}{row[1]:12.0%}{row[2]:13.0%}{row[3]:9.0%}   {'pass' if row[2] >= .8 else 'FAIL'}")

if __name__ == "__main__":
    asyncio.run(main())
