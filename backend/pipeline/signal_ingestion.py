"""Signal ingestion — entry point for all organizational signals.

Accepts any signal type through domain configuration.
Enforces anonymization at ingestion (ethical guardrail).
"""
from __future__ import annotations

from datetime import datetime
from typing import Any, Dict, List, Optional
from uuid import UUID, uuid4

from core.ethical_guardrails import anonymize_signal
from models import ProcessedSignal, RawSignal, SignalType


# Fields the six detectors read directly. test_detection_repair.py checks that
# every field a detector reads can reach it.
DETECTOR_FIELDS = frozenset({
    "anonymous",
    "approval_window_minutes",
    "approver_count",
    "batch_size",
    "bypass",
    "changes_per_hour",
    "completion_rate",
    "cross_department",
    "dismissed",
    "escalation_skipped",
    "exception",
    "export_volume_mb",
    "is_exception",
    "minimum_effort",
    "off_hours",
    "outcome_changed",
    "post_incident_silence_hours",
    "post_test_score",
    "precedes_approval",
    "privilege_count",
    "repeat_finding",
    "retracted",
    "review_cycle_days",
    "risk_level",
    "self_vs_external_gap",
    "shared_credential",
    "stale_access",
    "validation_complete",
})


class SignalIngestionEngine:
    """Ingest, anonymize, and normalize organizational signals."""

    def __init__(self, domain_config: Optional[Dict] = None):
        self._domain_config = domain_config or {}
        self._signal_buffer: List[ProcessedSignal] = []

    def ingest(self, raw: RawSignal) -> ProcessedSignal:
        """Process a single raw signal.

        1. Anonymize PII at ingestion (hard guardrail)
        2. Extract features for classification
        3. Return ProcessedSignal ready for the pipeline
        """
        # ETHICAL GUARDRAIL: anonymize before anything else
        clean_data = anonymize_signal(raw.data)

        features = self._extract_features(raw.signal_type, clean_data)
        team_id = clean_data.get("team_id") or clean_data.get("department")
        system_id = clean_data.get("system_id") or clean_data.get("system")

        processed = ProcessedSignal(
            id=uuid4(),
            raw_signal_id=raw.id,
            signal_type=raw.signal_type,
            timestamp=raw.timestamp,
            features=features,
            team_id=str(team_id) if team_id else None,
            system_id=str(system_id) if system_id else None,
            anonymized=True,
        )
        self._signal_buffer.append(processed)
        return processed

    def ingest_batch(self, signals: List[RawSignal]) -> List[ProcessedSignal]:
        return [self.ingest(s) for s in signals]

    def flush_buffer(self) -> List[ProcessedSignal]:
        buffered = self._signal_buffer[:]
        self._signal_buffer.clear()
        return buffered

    def _extract_features(
        self, signal_type: SignalType, data: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Extract classification-relevant features from signal data."""
        extractors = {
            SignalType.ACCESS_LOG: self._features_access_log,
            SignalType.AUDIT_REVIEW: self._features_audit_review,
            SignalType.INCIDENT_RESPONSE: self._features_incident_response,
            SignalType.COMMUNICATION: self._features_communication,
            SignalType.APPROVAL_WORKFLOW: self._features_approval_workflow,
            SignalType.TRAINING_COMPLETION: self._features_training,
            SignalType.CUSTOM: self._features_custom,
        }
        extractor = extractors.get(signal_type, self._features_custom)
        return extractor(data)

    # ── Feature extractors per signal type ───────────

    @staticmethod
    def _pick(data: Dict, names: Dict[str, str]) -> Dict:
        """Keep only what was actually reported.

        A missing value is left out. It is never filled in, because a made-up
        zero (for example "0 seconds spent on review") reads as drift.
        Fields the detectors read directly are passed through unchanged.
        """
        out = {feature: data[key] for feature, key in names.items() if data.get(key) is not None}
        out.update({k: data[k] for k in DETECTOR_FIELDS if data.get(k) is not None})
        return out

    def _features_access_log(self, data: Dict) -> Dict:
        return self._pick(data, {
            "access_frequency": "access_count",
            "unique_resources": "unique_resources",
            "after_hours_access": "after_hours",
            "approval_chain_length": "approval_chain_length",
            "access_type": "access_type",
            "role_match": "role_match",
            "time_since_last_review": "days_since_review",
        })

    def _features_audit_review(self, data: Dict) -> Dict:
        return self._pick(data, {
            "review_duration_seconds": "review_duration",
            "outcome_variance": "outcome_variance",
            "rubber_stamp_score": "rubber_stamp_score",
            "items_reviewed": "items_reviewed",
            "findings_ratio": "findings_ratio",
            "reviewer_count": "reviewer_count",
        })

    def _features_incident_response(self, data: Dict) -> Dict:
        return self._pick(data, {
            "detection_to_action_hours": "detection_to_action_hours",
            "escalation_count": "escalation_count",
            "silence_duration_hours": "silence_hours",
            "severity_reported": "severity",
            "narrative_depth": "narrative_word_count",
            "follow_up_count": "follow_up_count",
        })

    def _features_communication(self, data: Dict) -> Dict:
        return self._pick(data, {
            "escalation_chain_used": "escalation_used",
            "reporting_frequency": "report_count",
            "informal_mentions": "informal_mentions",
            "formal_log_count": "formal_logs",
            "silence_periods_count": "silence_periods",
            "avg_response_time_hours": "avg_response_hours",
        })

    def _features_approval_workflow(self, data: Dict) -> Dict:
        out = self._pick(data, {
            "exception_requests": "exception_count",
            "bypass_events": "bypass_count",
            "single_approver": "single_approver",
            "approval_window_hours": "approval_window_hours",
            "high_risk_action": "high_risk",
        })
        # Who did the required check: "person", "automatic" or "none". An approved
        # automatic check is a check. Any other word is not guessed at.
        done = {"person": True, "automatic": True, "none": False}.get(str(data.get("check_by") or "").strip().lower())
        if done is not None:
            out["validation_complete"] = done
        if "approval_window_hours" in out:
            out["compressed_window"] = out["approval_window_hours"] < 4
        return out

    def _features_training(self, data: Dict) -> Dict:
        return self._pick(data, {
            "completion_rate": "completion_rate",
            "repeat_failures": "repeat_failures",
            "time_to_complete_hours": "time_to_complete",
            "behavioral_change_score": "behavioral_change",
            "days_overdue": "days_overdue",
            "avoidance_signals": "avoidance_count",
        })

    def _features_custom(self, data: Dict) -> Dict:
        # Pass through custom domain signal features
        return {k: v for k, v in data.items() if k not in {"team_id", "system_id", "department", "system"}}
