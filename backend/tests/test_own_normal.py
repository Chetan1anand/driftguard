"""A team's own normal: learned once, then fixed."""
import asyncio
from datetime import datetime, timedelta

from models import RawSignal, SignalType
from pipeline.orchestrator import DriftGuardPipeline


def _access(resources, n=20, **extra):
    return [RawSignal(signal_type=SignalType.ACCESS_LOG, source="test", timestamp=datetime.utcnow() - timedelta(hours=i),
                      data={"access_count": 150, "unique_resources": resources, "role_match": True, "team_id": "t", **extra}) for i in range(n)]


def _patterns(pipe, signals):
    return {c.pattern.value for c in asyncio.run(pipe.process(signals, team_id="t")).active_patterns}


def test_busy_records_team_is_not_flagged_for_its_ordinary_work():
    pipe = DriftGuardPipeline()
    pipe.learn_normal(_access(60), "t")
    assert _patterns(pipe, _access(60)) == set()


def test_access_outside_the_role_is_flagged():
    pipe = DriftGuardPipeline()
    pipe.learn_normal(_access(60), "t")
    assert "Hoarding" in _patterns(pipe, _access(60, role_match=False))


def test_reading_records_does_not_change_the_normal():
    pipe = DriftGuardPipeline()
    pipe.learn_normal(_access(60), "t")
    drifting = _access(60, role_match=False)
    for _ in range(5):
        assert "Hoarding" in _patterns(pipe, drifting)


def test_owner_is_asked_when_normal_already_looks_like_drift():
    questions = DriftGuardPipeline().learn_normal(_access(60, role_match=False), "t")
    assert any(q.startswith("Hoarding") for q in questions)
