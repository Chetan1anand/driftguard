"""DG-359. Design and marks: ChatGPT. Code: Claude. Invented data only. See PROTOCOL.md.

    python run.py CODE_DIR OUT.csv [SEED]
"""
import sys, os, random, csv, asyncio, logging, warnings, hashlib
warnings.filterwarnings("ignore"); logging.disable(50)
code, out = os.path.abspath(sys.argv[1]), sys.argv[2]; seed = sys.argv[3] if len(sys.argv) > 3 else "20261231"
sys.argv = ["x"]; sys.path[:0] = [code + "/backend", code + "/validation"]
import business_test as bt
from datetime import datetime, timedelta
from models import RawSignal, SignalType as T
from pipeline.orchestrator import DriftGuardPipeline

K, NOW, TEAMS = list(T)[:6], datetime(2026, 12, 28), 100
SOC = dict(access=(40, 150), res=(10, 40), window=(.5, 4), review=(45, 300), late=.5)
SIGN = {"reviews": (T.AUDIT_REVIEW, bt.DRIFT["Fatigue"][T.AUDIT_REVIEW]), "dismissed": (T.ACCESS_LOG, lambda r: dict(dismissed=True))}

def rows(n, r, load=1, quick=1.0, sign=None):
    out = []
    for i in range(n):
        t = K[i % 6]; d = bt.normal(t, SOC, r)
        if t is T.ACCESS_LOG: d["access_count"] *= load
        if t is T.AUDIT_REVIEW: d["items_reviewed"] *= load; d["review_duration"] = int(d["review_duration"] * quick)
        out.append((t, d))
    if sign:
        kind, f = SIGN[sign]; idx = [i for i, x in enumerate(out) if x[0] is kind]
        for i in r.sample(idx, round(len(idx) * .25)): out[i][1].update(f(r))
    return out

def sig(rs, r, missing=0):
    if missing: rs = [rs[i] for i in sorted(r.sample(range(len(rs)), round(len(rs) * (1 - missing))))]
    # spread evenly over the last 14 days
    return [RawSignal(signal_type=t, source="invented", timestamp=NOW - timedelta(days=14 * i / len(rs)), data={**d, "team_id": "t"}) for i, (t, d) in enumerate(rs)]

TESTS = [("01", dict(), 0), ("02", dict(load=3), 0), ("03", dict(sign="reviews"), 0), ("04", dict(sign="reviews"), .15), ("05", dict(sign="reviews"), 0),
         ("extra: dismissed", dict(sign="dismissed"), 0), ("extra: dismissed, 15% missing", dict(sign="dismissed"), .15), ("extra: 3x, reviews 40% shorter", dict(load=3, quick=.6), 0)]

async def look(p, s):
    rep = await p.process(s, team_id="t")
    a = {c.pattern.value: c.confidence for c in rep.active_patterns}
    return a.get("Fatigue", 0.0), sorted(a), bool(rep.metadata.get("questions"))

async def main():
    table, trace = [], []
    for limits in ("own normal", "fixed limits"):
        for n in (1000, 120):
            for name, how, missing in TESTS:
                if limits == "fixed limits" and how.get("sign"): continue
                fat = other = asked = falls = after = 0
                for i in range(TEAMS):
                    r = random.Random(f"{seed}-{n}-{name}-{i}"); p = DriftGuardPipeline()
                    base = sig(rows(120, r), r)
                    if limits == "own normal": p.learn_normal(base, "t")
                    score, named, q = await look(p, sig(rows(n, r, **how), r, missing))
                    fat += score > 0; other += any(x != "Fatigue" for x in named); asked += q
                    if name == "05":
                        later, named2, _ = await look(p, sig(rows(n, r), r)); falls += later < score; after += later > 0; named = named + [later] + named2
                    trace.append(repr((limits, n, name, i, score, named, q)))
                table.append([limits, n, name, fat, other, asked, falls if name == "05" else "", after if name == "05" else ""])
                print(table[-1], flush=True)
    w = csv.writer(open(out, "w")); w.writerow("limits,recent_records,test,fatigue_named_of_100,another_drift_named_of_100,owner_asked_of_100,score_fell_of_100,fatigue_still_named_after_recovery_of_100".split(",")); w.writerows(table)
    print("fingerprint of every answer:", hashlib.sha256("\n".join(trace).encode()).hexdigest())

asyncio.run(main())
