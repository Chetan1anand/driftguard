"""Guards against the detection faults found on 25 December 2026."""
import asyncio
import glob
import os
import re
from datetime import datetime, timedelta

from models import RawSignal, SignalType
from pipeline.orchestrator import DriftGuardPipeline
from pipeline.signal_ingestion import DETECTOR_FIELDS, SignalIngestionEngine
from pipeline.temporal_weighting import TemporalWeightingEngine

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _signal(kind, data, days_ago=1.0):
    return RawSignal(signal_type=kind, source="test", timestamp=datetime.utcnow() - timedelta(days=days_ago), data={**data, "team_id": "t"})


def _patterns(signals):
    report = asyncio.run(DriftGuardPipeline().process(signals, team_id="t"))
    return {c.pattern.value for c in report.active_patterns}


def test_every_field_a_detector_reads_can_reach_it():
    supplied = set(DETECTOR_FIELDS) | set(re.findall(r'^\s+"(\w+)": "\w+",', open(os.path.join(HERE, "pipeline/signal_ingestion.py")).read(), re.M))
    read = set()
    for path in glob.glob(os.path.join(HERE, "pipeline/agents/*.py")):
        text = open(path).read()
        read |= set(re.findall(r'features\.get\("(\w+)"', text)) | set(re.findall(r'_avg_feature\(\w+, "(\w+)"', text))
    assert read and read <= supplied


def test_missing_values_are_left_out_not_made_zero():
    processed = SignalIngestionEngine().ingest(_signal(SignalType.AUDIT_REVIEW, {"items_reviewed": 4}))
    assert processed.features == {"items_reviewed": 4}


def test_weight_does_not_grow_with_the_number_of_signals():
    for count in (5, 500):
        engine = TemporalWeightingEngine()
        now = datetime.utcnow()
        weight = engine._exponential_decay_weight([now - timedelta(days=14 * i / count) for i in range(count)])
        assert 0.75 <= weight <= 1.25


def test_quiet_team_without_incidents_is_not_an_alert():
    calls = [_signal(SignalType.COMMUNICATION, {"formal_logs": 3, "informal_mentions": 1, "silence_periods": 0}, d) for d in range(1, 13)]
    assert _patterns(calls) == set()


def test_skipped_controls_are_named_overconfidence():
    calls = [_signal(SignalType.APPROVAL_WORKFLOW, {"bypass_count": 2, "exception_count": 5, "single_approver": True}, d) for d in range(1, 9)]
    assert "Overconfidence" in _patterns(calls)
