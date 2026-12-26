"""Study S-001. python run.py CODE_DIR METHOD OUT.csv   (METHOD: own, fixed, simple)"""
import asyncio, csv, logging, math, os, random, sys, warnings
warnings.filterwarnings("ignore"); logging.disable(50)
CODE, METHOD, OUT = sys.argv[1:4]
sys.path[:0] = [os.path.join(CODE, "backend"), os.path.join(CODE, "validation")]
from datetime import datetime, timedelta
from statistics import NormalDist, fmean, pvariance
import business_test as bt
import daily_scenarios as ds
from models import RawSignal, SignalType as T
from pipeline.orchestrator import DriftGuardPipeline
from pipeline.signal_ingestion import SignalIngestionEngine

N, SEED, KINDS = int(os.environ.get("N", 400)), 20261226, list(T)[:6]
FAR = {T.ACCESS_LOG: lambda d, r: dict(unique_resources=d["unique_resources"] * 3, access_count=d["access_count"] * 3)}
DRIFTS = {**bt.DRIFT, "Far_more_records": FAR}
HEALTHY = {"Ordinary weeks": None, "Busy season": ds.busy, "New staff": ds.new_staff, "Incident handled openly": ds.real_incident}


def business(r):
    lo, res, win, rev = r.randint(2, 80), r.randint(1, 30), r.uniform(.5, 24), r.randint(45, 300)
    return dict(access=(lo, lo * r.randint(2, 4)), res=(res, res * r.randint(2, 4)), window=(win, win * r.uniform(3, 8)), review=(rev, rev * r.randint(2, 5)), late=r.uniform(.02, .6))


def records(b, r, n, messy, change=None, signs=None, share=0.0):
    out, now = [], datetime.utcnow()
    for i in range(n):
        t = KINDS[i % 6]; d = bt.normal(t, b, r)
        if change: change(t, d, r)
        if signs and t in signs and r.random() < share:
            f = signs[t]; d.update(f(d, r) if f.__code__.co_argcount == 2 else f(r))
        if messy:
            d = {k: v if isinstance(v, bool) else type(v)(v * r.lognormvariate(0, .35)) for k, v in d.items() if r.random() >= .15}
            if "completion_rate" in d: d["completion_rate"] = min(d["completion_rate"], 1.0)
        out.append(RawSignal(signal_type=t, source="invented", timestamp=now - timedelta(days=r.uniform(0, 14)), data={**d, "team_id": "t"}))
    return out


def simple(normal, recent):
    def table(sig):
        x = {}
        for s in sig:
            for k, v in s.data.items():
                if isinstance(v, (int, float)): x.setdefault((s.signal_type, k), []).append(float(v))
        return x
    a, b = table(normal), table(recent)
    keys = [k for k in a if k in b and len(a[k]) >= 5 and len(b[k]) >= 4]
    cut = NormalDist().inv_cdf(1 - .05 / (2 * max(len(keys), 1)))
    for k in keys:
        se = math.sqrt(max(pvariance(a[k]), 1e-9) * (1 / len(a[k]) + 1 / len(b[k])))
        if abs(fmean(b[k]) - fmean(a[k])) / se > cut: return True
    return False


async def look(pipe, normal, recent):
    if METHOD == "simple": return ({"changed"} if simple(normal, recent) else set()), False
    if METHOD == "fixed":
        rep = await pipe.process(recent); pipe.get_temporal_engine()._history.clear()
        return {c.pattern.value for c in rep.active_patterns}, False
    pipe.learn_normal(normal, "t")
    own, sig = pipe._normals["t"], SignalIngestionEngine().ingest_batch(recent)
    asked = bool(own.ask_owner(sig)) if hasattr(own, "ask_owner") else False
    return {c.pattern.value for c in own.compare(sig) if c.confidence >= .15}, asked


async def main():
    pipe, rows = DriftGuardPipeline(), []
    cells = [("healthy", k, 0.0) for k in HEALTHY] + [("drift", k, s) for k in DRIFTS for s in (.1, .2, .3, .5)]
    for messy in (False, True):
        for kind, name, share in cells:
            r = random.Random(f"{SEED}-{messy}-{name}-{share}"); named = any_ = asked = 0
            for _ in range(N):
                b = business(r); normal = records(b, r, 120, messy)
                recent = records(b, r, 60, messy, HEALTHY.get(name)) if kind == "healthy" else records(b, r, 60, messy, None, DRIFTS[name], share)
                p, q = await look(pipe, normal, recent)
                want = "Hoarding" if name == "Far_more_records" else name
                named += want in p; any_ += bool(p); asked += q
            rows.append(["messy" if messy else "clean", kind, name, share, N, named, any_, asked])
    csv.writer(open(OUT, "w")).writerows([["data", "kind", "name", "share", "teams", "named", "any_alert", "asked"], *rows])

asyncio.run(main())
