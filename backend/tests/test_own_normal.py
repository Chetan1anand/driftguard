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


def test_a_moderate_rise_asks_the_owner_and_accuses_no_one():
    pipe = DriftGuardPipeline()
    pipe.learn_normal(_access(60), "t")
    rep = asyncio.run(pipe.process(_mixed(6, 14), team_id="t"))
    assert rep.active_patterns == []
    assert rep.metadata["questions"] == ["On 6 days, more records than usual were opened. Is there a work reason for it?"]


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


def _days(counts):
    from pipeline.signal_ingestion import SignalIngestionEngine
    from datetime import datetime
    from models import RawSignal, SignalType
    return SignalIngestionEngine().ingest_batch([
        RawSignal(signal_type=SignalType.ACCESS_LOG, source="invented", timestamp=datetime(2026, 12, 1), data={"unique_resources": c, "access_count": c, "role_match": True, "team_id": "t"})
        for c in counts])


def test_few_records_one_busier_day_is_left_alone_but_an_extreme_one_is_asked():
    from pipeline.own_normal import OwnNormal
    own = OwnNormal.learn(_days([20, 22, 24, 26, 28, 30] * 2))
    assert own.ask_owner(_days([22, 25, 50, 27])) == []
    assert own.ask_owner(_days([22, 25, 300, 27]))
    assert own.ask_owner(_days([55, 25, 50, 60]))


def test_busy_days_are_counted_against_the_teams_own_past():
    from pipeline.own_normal import OwnNormal
    steady = OwnNormal.learn(_days([20, 22, 24, 26, 28, 30] * 5))
    uneven = OwnNormal.learn(_days([20, 22, 24, 26, 28, 30, 25, 27, 23, 60, 21, 29] * 3))
    recent = _days([22, 25, 27, 60, 24, 60, 26, 28, 60, 21, 23, 25])
    assert steady.ask_owner(recent)
    assert uneven.ask_owner(recent) == []


def test_too_little_to_compare_is_said_and_never_left_silent():
    from pipeline.own_normal import OwnNormal
    usual = [20, 22, 24, 26, 28, 30]
    assert "don't know enough" in OwnNormal.learn(_days(usual)).not_enough(_days(usual))
    assert "don't know enough" in OwnNormal.learn(_days(usual * 3)).not_enough(_days([25, 26]))
    assert "don't know enough" in OwnNormal.learn([]).not_enough([])
    assert OwnNormal.learn(_days(usual * 4)).not_enough(_days(usual)) == ""


def test_new_team_in_an_ordinary_week_gets_a_note_not_silence():
    from pipeline.own_normal import OwnNormal
    usual = [20, 22, 24, 26, 28, 30]
    new = OwnNormal.learn(_days(usual * 2))
    assert new.ask_owner(_days(usual)) == []
    assert "early look" in new.not_enough(_days(usual))
    assert "early look" in OwnNormal.learn(_days(usual * 4)).not_enough(_days(usual[:4]))


def test_new_team_one_day_at_three_times_the_usual_is_asked():
    from pipeline.own_normal import OwnNormal
    own = OwnNormal.learn(_days([2, 3, 2, 3, 3, 2, 3, 2, 3, 2, 3]))
    assert own.ask_owner(_days([9, 2, 3]))


def _teach_and_check(kind, usual, sign, share, missing=None):
    """20 ordinary records, then 20 in which a share carries the sign."""
    from pipeline.own_normal import OwnNormal
    from pipeline.signal_ingestion import SignalIngestionEngine
    from models import RawSignal
    def rows(n_sign):
        out = []
        for i in range(20):
            d = {**usual, **(sign if i < n_sign else {})}
            if missing and i % 5 == 4:
                d.pop(missing)
            out.append(RawSignal(signal_type=kind, source="invented", timestamp=datetime.utcnow(), data=d))
        return SignalIngestionEngine().ingest_batch(out)
    own = OwnNormal.learn(rows(0))
    again = OwnNormal.from_dict(own.to_dict())
    found = {c.pattern.value for c in own.compare(rows(round(20 * share)))}
    assert found == {c.pattern.value for c in again.compare(rows(round(20 * share)))}
    return found


def test_a_mild_but_steady_sign_is_no_longer_invisible():
    usual = dict(completion_rate=.9, behavioral_change=.5)
    sign = dict(completion_rate=.99, behavioral_change=.1)
    assert _teach_and_check(SignalType.TRAINING_COMPLETION, usual, sign, .25) == {"Compliance_Theater"}
    assert _teach_and_check(SignalType.TRAINING_COMPLETION, usual, sign, .30, "completion_rate") == {"Compliance_Theater"}
    assert _teach_and_check(SignalType.TRAINING_COMPLETION, usual, sign, 0) == set()
    assert _teach_and_check(SignalType.TRAINING_COMPLETION, usual, sign, .05) == set()


def test_a_normal_taught_before_the_repair_still_loads():
    from pipeline.own_normal import OwnNormal
    old = OwnNormal.learn(_days([20, 22, 24, 26, 28, 30] * 4)).to_dict()
    old.pop("steady")
    assert OwnNormal.from_dict(old).compare(_days([20, 22, 24, 26, 28, 30])) == []
