"""New teams with few records: is anything said, or is there silence? Invented data only.

    python validation/repair_shop/check_new_teams.py SEED

"said" = the owner reads a question or the "too few records" note.
"""
import asyncio, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import business_test  # sets the import path
from datetime import datetime, timedelta
from models import RawSignal, SignalType as T
from pipeline.orchestrator import DriftGuardPipeline

N = 400
# earlier records, recent records, enough to compare?
SIZES = [(0, 12), (5, 12), (10, 12), (15, 12), (19, 12), (40, 3), (40, 5), (20, 6), (40, 20), (80, 40)]


def days(lo, hi, n, r, messy):
    out = []
    for i in range(n):
        a = r.randint(lo, hi)
        d = {"access_count": a, "unique_resources": max(1, round(a * r.uniform(.4, .8))), "role_match": True, "days_since_review": r.randint(5, 85)}
        if messy:
            d = {k: v for k, v in d.items() if r.random() > .15}
        out.append(RawSignal(signal_type=T.ACCESS_LOG, source="invented", timestamp=datetime.utcnow() - timedelta(hours=i), data={**d, "team_id": "t"}))
    return out


async def main(seed):
    r, pipe = random.Random(seed), DriftGuardPipeline()
    print("earlier recent data    said  note  question  alerted")
    for messy in (False, True):
        for a, b in SIZES:
            said = note = ask = hit = 0
            for _ in range(N):
                lo = r.randint(3, 60); hi = round(lo * r.uniform(1.5, 3))
                pipe.learn_normal(days(lo, hi, a, r, messy), "t")
                rep = await pipe.process(days(lo, hi, b, r, messy), team_id="t")
                pipe.get_temporal_engine()._history.clear()
                q, n = bool(rep.metadata.get("questions")), bool(rep.metadata.get("not_enough"))
                said += q or n; note += n; ask += q; hit += bool(rep.active_patterns)
            print(f"{a:7d} {b:6d} {'messy' if messy else 'clean'} {said/N:6.0%} {note/N:5.0%} {ask/N:9.0%} {hit/N:8.0%}", flush=True)


asyncio.run(main(sys.argv[1]))
