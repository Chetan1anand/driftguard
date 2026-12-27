"""Run a file of cases against the current detector. Invented data only.

    python validation/repair_shop/run_cases.py FILE.json [--repair-off]
"""
import asyncio, json, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import business_test  # sets the import path
from datetime import datetime, timedelta
from models import RawSignal, SignalType as T
from pipeline import own_normal
from pipeline.orchestrator import DriftGuardPipeline

N = 200


def team(case, n, r, changed):
    lo_hi, out = case["normal"], []
    c = case.get("changed", {}) if changed else {}
    # "changed_days" changes exactly that many days; "share" draws them by chance
    exact = set(r.sample(range(n), min(n, c["changed_days"]))) if "changed_days" in c else None
    for i in range(n):
        d = {k: r.uniform(*v) for k, v in lo_hi.items()}
        if c and (i in exact if exact is not None else r.random() < c["share"]):
            for k, v in c.get("multiply", {}).items():
                d[k] *= r.uniform(*v)
        d = {k: max(0, round(v)) for k, v in d.items()}
        out.append(RawSignal(signal_type=T.ACCESS_LOG, source="invented", timestamp=datetime.utcnow() - timedelta(hours=i),
                             data={**d, "role_match": True, "days_since_review": r.randint(5, 85), "team_id": "t"}))
    return out


async def main(path, off):
    if off:
        own_normal.FAR_ABOVE = float("inf")
    r, pipe, ok = random.Random(1), DriftGuardPipeline(), 0
    cases = json.load(open(path))
    for case in cases:
        hit = hoard = asked = told = silent = 0
        for _ in range(N):
            pipe.learn_normal(team(case, case.get("normal_records", 40), r, False), "t")
            rep = await pipe.process(team(case, case.get("recent_records", 20), r, True), team_id="t")
            pipe.get_temporal_engine()._history.clear()
            found = {c.pattern.value for c in rep.active_patterns}
            hit += bool(found); hoard += "Hoarding" in found; q = bool(rep.metadata.get("questions")); asked += q; told += q or bool(rep.metadata.get("not_enough")); silent += not (q or "Hoarding" in found)
        want = case["expect"]
        good = {"alert": hoard / N >= .80, "no_alert": hit / N <= .10, "ask_owner": told / N >= .80 and hit / N <= .10, "not_silent": silent / N <= .20}[want]
        ok += good
        print(f"{case['id']:8s}{case['story'][:58]:60s}{want:10s}alert {hoard/N:4.0%}  any {hit/N:4.0%}  asked {asked/N:4.0%}  asked or note {told/N:4.0%}  {'pass' if good else 'FAIL'}")
    print(f"\n{ok} of {len(cases)} cases passed" + (" (repair switched off)" if off else ""))


if __name__ == "__main__":
    asyncio.run(main(sys.argv[1], "--repair-off" in sys.argv))
