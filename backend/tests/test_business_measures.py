"""Study BM-001: skipped checks, read against the team's own normal. Healthcare is a business here."""
import json
from datetime import datetime
from pathlib import Path

import yaml

from models import RawSignal, SignalType
from pipeline.orchestrator import DriftGuardPipeline
from pipeline.own_normal import OwnNormal

ROOT = Path(__file__).resolve().parents[2]


def items(n, unchecked, **more):
    """`unchecked` of every 100 items go out without the check."""
    return [RawSignal(signal_type=SignalType.APPROVAL_WORKFLOW, source="invented", timestamp=datetime(2026, 12, 28),
                      data={"team_id": "t", "approval_window_hours": 24, **(more or {"validation_complete": i % 100 >= unchecked})}) for i in range(n)]


async def hurry(recent, usual=2):
    p = DriftGuardPipeline()
    p.learn_normal(items(1000, usual), "t")
    return [c.reasoning for c in (await p.process(recent, team_id="t")).active_patterns if c.pattern.value == "Hurry"]


async def test_a_real_rise_is_told_in_plain_words():
    said = await hurry(items(1000, 10))
    assert said == ["10% of items were released without the required check. This team's usual is 2%."]


async def test_the_usual_share_is_left_alone():
    assert await hurry(items(1000, 3)) == []


async def test_a_team_that_always_had_ten_percent_is_compared_with_itself():
    assert await hurry(items(1000, 10), usual=10) == []


async def test_an_approved_automatic_check_is_a_check():
    assert await hurry(items(1000, 0, check_by="automatic", validation_complete=False)) == []


async def test_when_every_check_vanishes_the_owner_is_also_asked():
    said = await hurry(items(1000, 100))
    assert len(said) == 1 and "Has an approved automatic check taken over?" in said[0]


async def test_too_few_items_are_not_judged_by_this_measure():
    n = OwnNormal.learn(DriftGuardPipeline()._ingestion.ingest_batch(items(20, 0)))
    assert n._checks_skipped(DriftGuardPipeline()._ingestion.ingest_batch(items(1000, 50))) is None


def test_the_measure_survives_a_restart():
    n = OwnNormal.learn(DriftGuardPipeline()._ingestion.ingest_batch(items(100, 2)))
    assert OwnNormal.from_dict(json.loads(json.dumps(n.to_dict()))).checks == (2, 100)
    old = n.to_dict(); old.pop("checks")
    assert OwnNormal.from_dict(old).checks == (0, 0)


def test_healthcare_settings_hold_nothing_clinical():
    text = (ROOT / "backend/domain/configs/healthcare.yaml").read_text(encoding="utf-8")
    kinds = " ".join(s["type"] for s in yaml.safe_load(text)["signals"])
    assert not any(w in kinds for w in ("prescription", "clinical", "diagnos", "treatment", "patient"))
