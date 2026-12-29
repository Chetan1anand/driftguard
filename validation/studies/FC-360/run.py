"""FC-360. Invented data only. See PROTOCOL.md.   python run.py [OUT.csv]"""
import sys, os, random, csv, asyncio, logging, warnings
warnings.filterwarnings("ignore"); logging.disable(50)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../backend"))
from datetime import datetime, timedelta
from models import RawSignal, SignalType as T
from pipeline.orchestrator import DriftGuardPipeline

START, TEAMS, DAYS = datetime(2026, 12, 14), 100, 10


def items(n, r, usual, last_day=None, automatic=None, extra=0):
    """Ten working days of items. `last_day` replaces the unchecked share on the last day."""
    rs, more = [], set(r.sample(range(n), extra))
    for i in range(n):
        day = i * DAYS // n
        share = last_day if last_day is not None and day == DAYS - 1 else usual
        d = dict(team_id="t", approval_window_hours=r.uniform(8, 48), exception_count=r.randint(0, 1), single_approver=r.random() < .1,
                 validation_complete=not automatic and i not in more and r.random() >= share)
        if automatic == "said": d["check_by"] = "automatic"
        rs.append(RawSignal(signal_type=T.APPROVAL_WORKFLOW, source="invented", timestamp=START + timedelta(days=day, hours=9), data=d))
    return rs


STORIES = {"A": (1000, dict(automatic="said")), "A2": (1000, dict(automatic="not said")), "B": (120, dict(last_day=.6)),
           "C": (1000, dict(last_day=.2)), "D": (1000, dict(last_day=1.0)), "M": (120, dict(extra=2))}


async def main():
    table = []
    for story, (n, how) in STORIES.items():
        hurry = asked = other = 0
        for i in range(TEAMS):
            r = random.Random(f"FC-360-{story}-{i}"); usual = r.uniform(.01, .03)
            p = DriftGuardPipeline(); p.learn_normal(items(n, r, usual), "t")
            found = (await p.process(items(n, r, usual * r.uniform(.7, 1.3), **how), team_id="t")).active_patterns
            said = [c.reasoning for c in found if c.pattern.value == "Hurry"]
            hurry += bool(said); asked += any("automatic check" in s for s in said); other += any(c.pattern.value != "Hurry" for c in found)
        table.append([story, n, hurry, asked, other]); print(*table[-1], flush=True)
    if len(sys.argv) > 1:
        w = csv.writer(open(sys.argv[1], "w", newline=""), lineterminator="\n")
        w.writerow(["story", "items", "hurry_named_of_100", "automatic_check_question_of_100", "another_drift_named_of_100"]); w.writerows(table)
asyncio.run(main())
