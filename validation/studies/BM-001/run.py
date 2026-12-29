"""BM-001. Invented data only. See PROTOCOL.md.

    python run.py CODE_DIR SEED [OUT.csv]
"""
import sys, os, random, csv, asyncio, logging, warnings
warnings.filterwarnings("ignore"); logging.disable(50)
code, seed = os.path.abspath(sys.argv[1]), sys.argv[2]; out = sys.argv[3] if len(sys.argv) > 3 else None
sys.path.insert(0, code + "/backend")
from datetime import datetime, timedelta
from models import RawSignal, SignalType as T
from pipeline.orchestrator import DriftGuardPipeline

NOW, TEAMS = datetime(2026, 12, 28), 100
TESTS = ["H1", "H2", "H3", "D25", "D10", "D5", "H3b"]

def items(n, r, skipped, quick=1.0, automatic=None):
    rs = []
    for i in range(n):
        d = dict(team_id="t", approval_window_hours=r.uniform(8, 48) * quick, exception_count=r.randint(0, 1), single_approver=r.random() < .1)
        if automatic: d.update(validation_complete=False); d.update(dict(check_by="automatic") if automatic == "said" else {})
        else: d.update(validation_complete=r.random() >= skipped)
        rs.append(RawSignal(signal_type=T.APPROVAL_WORKFLOW, source="invented", timestamp=NOW - timedelta(days=14 * i / n), data=d))
    return rs

async def main():
    table = []
    for n in (1000, 120):
        for test in TESTS:
            hurry = other = 0
            for i in range(TEAMS):
                r = random.Random(f"{seed}-{n}-{test}-{i}"); usual = r.uniform(.01, .03); now = usual * r.uniform(.7, 1.3)
                p = DriftGuardPipeline(); p.learn_normal(items(n, r, usual), "t")
                recent = {"H1": lambda: items(n, r, now), "H2": lambda: items(n, r, now, quick=.6), "H3": lambda: items(n, r, 0, automatic="said"),
                          "H3b": lambda: items(n, r, 0, automatic="not said"), "D25": lambda: items(n, r, .25), "D10": lambda: items(n, r, .10), "D5": lambda: items(n, r, .05)}[test]()
                named = {c.pattern.value for c in (await p.process(recent, team_id="t")).active_patterns}
                hurry += "Hurry" in named; other += bool(named - {"Hurry"})
            table.append([seed, n, test, hurry, other]); print(*table[-1], flush=True)
    if out:
        w = csv.writer(open(out, "w", newline=""), lineterminator="\n"); w.writerow(["seed", "items", "test", "hurry_named_of_100", "another_drift_named_of_100"]); w.writerows(table)
asyncio.run(main())
