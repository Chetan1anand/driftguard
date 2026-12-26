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


def _mixed(far, usual):
    return _access(180, n=far) + _access(60, n=usual)


def test_some_records_far_above_usual_are_flagged_even_in_the_right_role():
    pipe = DriftGuardPipeline()
    pipe.learn_normal(_access(60), "t")
    rep = asyncio.run(pipe.process(_mixed(6, 14), team_id="t"))
    assert [c.pattern.value for c in rep.active_patterns] == ["Hoarding"]
    assert "6 of 20 show far more records" in rep.active_patterns[0].reasoning


def test_whole_team_rising_asks_the_owner_and_is_never_silent():
    pipe = DriftGuardPipeline()
    pipe.learn_normal(_access(60), "t")
    rep = asyncio.run(pipe.process(_access(180), team_id="t"))
    assert rep.active_patterns == []
    assert "whole team" in rep.metadata["questions"][0]


def test_nothing_changed_asks_nothing():
    pipe = DriftGuardPipeline()
    pipe.learn_normal(_access(60), "t")
    assert asyncio.run(pipe.process(_access(60), team_id="t")).metadata["questions"] == []


def test_one_extreme_day_is_told_even_though_the_rest_look_ordinary():
    pipe = DriftGuardPipeline()
    pipe.learn_normal(_access(60), "t")
    rep = asyncio.run(pipe.process(_access(600, n=1) + _access(60, n=39), team_id="t"))
    assert "Hoarding" in [c.pattern.value for c in rep.active_patterns]
    assert rep.active_patterns[0].requires_human_review


def test_too_few_records_asks_instead_of_alerting():
    pipe = DriftGuardPipeline()
    pipe.learn_normal(_access(60, n=10), "t")
    rep = asyncio.run(pipe.process(_access(180, n=4), team_id="t"))
    assert "too few days" in rep.metadata["questions"][0]
    assert "Hoarding" not in [c.pattern.value for c in rep.active_patterns]
