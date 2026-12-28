"""Compare each team with its own normal, not with one fixed limit.

Each record is read against simple indicators for the six drifts. A record is
stronger evidence when several indicators meet in it. A drift is reported when
a team's recent records show clearly more of it than that team's own normal.

The normal is learned once, from a period the owner chooses, and then stays
fixed. It never updates itself: a normal that follows the team would slowly
learn the drift and stop seeing it. Only the owner can ask for a new one.
"""
from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass, field
from math import comb
from typing import Callable, Dict, List, Tuple

import numpy as np

from core.drift_patterns import DRIFT_PATTERNS
from models import DriftClassification, DriftPatternType as P, ProcessedSignal, Severity

MIN_NORMAL = 10     # records of one kind needed to know what is normal
MIN_RECENT = 4      # records of one kind needed to compare
MIN_CHANGE = 0.12   # smallest rise in evidence worth telling an owner about
MIN_Z = 2.5         # rise must also be larger than ordinary ups and downs
ALREADY_HIGH = 0.35 # normal that already looks like drift: ask the owner
# A second way of looking (repair R-003). The rule above can never see a mild sign,
# however steady it is. This one has no smallest rise. It asks for stronger certainty instead.
STEADY_Z = 3.6      # certainty needed from one kind of record
STEADY_Z_ALL = 3.0  # or from all kinds that can show the drift, taken together
STEADY_CHANGE, STEADY_CHANGE_ALL = 0.05, 0.03
NEVER_ZERO = 0.5    # a normal without one sign is still not taken as proof that it never happens
MIN_KNOWN = 6       # earlier records in which the sign could be read at all
FAR_ABOVE = 1.5     # this many times above the team's own high end: ask the owner
# Extreme openings are told as an alert, even one day. Opening many *different*
# records says more than reopening the same ones, so the second mark is higher.
EXTREME = {"unique_resources": 4.0, "access_frequency": 10.0}
MIN_FAR_DAYS = 2    # moderate rises on fewer days than this are left alone
SELDOM = 0.10       # and so are rises this team's own past would explain more often than this
FEW_NORMAL, FEW_RECENT = 20, 6  # with fewer access records than this, ask the owner
FAR_ONE_DAY = 2.5   # with few records, one day this far above the usual is worth a question
# Skipped checks (study BM-001): the share of items released without the required check.
# It describes the workflow, never a worker.
CHECKS_KNOWN = 30     # items needed in each period before the two shares are compared
CHECKS_RISE, CHECKS_TIMES = 0.03, 1.75  # smallest rise, and how many times the usual share
CHECKS_Z = 3.0        # certainty needed
CHECKS_GONE = 0.90    # nearly every item: ask whether an automatic check took over
TEAM_WIDE = 1.7     # when even the quietest records rise this much, the whole team has moved
REACH = {"unique_resources": "different records", "access_frequency": "records"}

F = Dict


def _on(key: str, test: Callable) -> Callable[[F], bool]:
    """A test on one entry. It remembers which entry it needs."""
    def check(f: F) -> bool:
        return f.get(key) is not None and test(f[key])
    check.key = key
    return check


def _over(k, n): return _on(k, lambda v: v > n)
def _under(k, n): return _on(k, lambda v: v < n)
def _yes(k): return _on(k, lambda v: v is True)
def _no(k): return _on(k, lambda v: v is False)

# (weight, what the owner reads, test). How many records were opened is not here:
# a fixed limit does not fit every team, so it is read against the team's own usual below.
INDICATORS: Dict[P, List[Tuple[float, str, Callable[[F], bool]]]] = {
    P.FATIGUE: [
        (.30, "reviews look rubber-stamped", _over("rubber_stamp_score", .5)),
        (.25, "review outcomes hardly vary", _under("outcome_variance", .1)),
        (.25, "very short reviews", _under("review_duration_seconds", 30)),
        (.30, "alerts dismissed", _yes("dismissed")),
        (.20, "large batch approvals", _over("batch_size", 5)),
    ],
    P.OVERCONFIDENCE: [
        (.35, "controls bypassed", _over("bypass_events", 0)),
        (.35, "controls bypassed", _yes("bypass")),
        (.25, "many exception requests", _over("exception_requests", 2)),
        (.20, "exceptions granted", lambda f: f.get("exception") is True or f.get("is_exception") is True),
        (.20, "one person approving alone", _yes("single_approver")),
        (.25, "high-risk action with one approver", lambda f: f.get("approver_count") == 1 and f.get("risk_level") in ("high", "critical")),
        (.15, "informal approval before the formal one", _yes("precedes_approval")),
    ],
    P.HURRY: [
        (.35, "approval windows under 4 hours", _under("approval_window_hours", 4)),
        (.25, "approval windows under 2 hours", _under("approval_window_hours", 2)),
        (.30, "approvals in under 10 minutes", _under("approval_window_minutes", 10)),
        (.20, "very thin incident notes", _under("narrative_depth", 20)),
        (.20, "no follow-up after incidents", lambda f: f.get("follow_up_count") == 0),
        (.25, "bursts of rapid changes", _over("changes_per_hour", 10)),
        (.30, "work released before checks finished", _no("validation_complete")),
        (.15, "review cycles cut short", _under("review_cycle_days", 2)),
    ],
    P.QUIET_FEAR: [
        (.30, "long silence around incidents", lambda f: max(f.get("silence_duration_hours") or 0, f.get("post_incident_silence_hours") or 0) > 48),
        (.25, "repeated silent periods", _over("silence_periods_count", 2)),
        (.30, "concerns raised informally, never logged", lambda f: (f.get("informal_mentions") or 0) > 0 and f.get("formal_log_count") == 0),
        (.15, "serious incident, no escalation", lambda f: f.get("escalation_count") == 0 and (f.get("severity_reported") or 0) > 2),
        (.30, "reports filed, then withdrawn", _yes("retracted")),
        (.20, "anonymous reports", _yes("anonymous")),
        (.15, "escalation skipped", _yes("escalation_skipped")),
    ],
    P.HOARDING: [
        (.50, "access beyond the role", _no("role_match")),
        (.25, "access not reviewed in 90 days", _over("time_since_last_review", 90)),
        (.20, "slow answers to access questions", _over("avg_response_time_hours", 72)),
        (.30, "too many privileges held", _over("privilege_count", 5)),
        (.25, "old access never removed", _yes("stale_access")),
        (.20, "shared logins", _yes("shared_credential")),
        (.20, "large exports", _over("export_volume_mb", 100)),
        (.15, "access across departments", _yes("cross_department")),
    ],
    P.COMPLIANCE_THEATER: [
        (.40, "training completed, behavior unchanged", lambda f: (f.get("completion_rate") or 0) > .95 and f.get("behavioral_change_score") is not None and f["behavioral_change_score"] < .2),
        (.30, "audits that find almost nothing", _under("findings_ratio", .05)),
        (.25, "poor recall after training", _under("post_test_score", 60)),
        (.20, "same finding again and again", _yes("repeat_finding")),
        (.15, "minimum-effort compliance", _yes("minimum_effort")),
        (.35, "audit changed nothing", _no("outcome_changed")),
        (.20, "self-assessment far above outside audit", _over("self_vs_external_gap", 20)),
    ],
}


# Some signs need two entries. When either is missing, the sign is unknown, not absent.
_PAIRS = {
    "exceptions granted": (("exception", "is_exception"),),
    "high-risk action with one approver": (("approver_count",), ("risk_level",)),
    "long silence around incidents": (("silence_duration_hours", "post_incident_silence_hours"),),
    "concerns raised informally, never logged": (("informal_mentions",), ("formal_log_count",)),
    "serious incident, no escalation": (("escalation_count",), ("severity_reported",)),
    "training completed, behavior unchanged": (("completion_rate",), ("behavioral_change_score",)),
    "no follow-up after incidents": (("follow_up_count",),),
}


def _readable(text: str, test: Callable[[F], bool], f: F) -> bool:
    """Could this sign be read in this record?"""
    groups = _PAIRS.get(text) or ((test.key,),)
    return all(any(f.get(k) is not None for k in group) for group in groups)


def _known_and_seen(signals: List[ProcessedSignal], pattern: P) -> Dict[str, List[Tuple[float, float]]]:
    """For each record: the weight of the signs that could be read, and of those that were there."""
    out: Dict[str, List[Tuple[float, float]]] = defaultdict(list)
    for s in signals:
        read = [(w, test(s.features)) for w, text, test in INDICATORS[pattern] if _readable(text, test, s.features)]
        if read:
            out[s.signal_type.value].append((sum(w for w, _ in read), sum(w for w, there in read if there)))
    return out


def _checks(signals: List[ProcessedSignal]) -> Tuple[int, int]:
    """Items released without the required check, and items where this is known."""
    known = [s.features["validation_complete"] for s in signals if isinstance(s.features.get("validation_complete"), bool)]
    return known.count(False), len(known)


def _strengths(signals: List[ProcessedSignal], pattern: P) -> Dict[str, List[float]]:
    out: Dict[str, List[float]] = defaultdict(list)
    for s in signals:
        out[s.signal_type.value].append(min(sum(w for w, _, test in INDICATORS[pattern] if test(s.features)), 1.0))
    return out


def _reach(signals: List[ProcessedSignal], key: str) -> List[float]:
    return [s.features[key] for s in signals if s.signal_type.value == "access_log" and s.features.get(key) is not None]


@dataclass
class OwnNormal:
    """One team's fixed picture of normal."""
    by_pattern: Dict[P, Dict[str, Tuple[float, float, int]]] = field(default_factory=dict)
    # for the second way of looking: total, total of squares, records, full weight
    steady: Dict[P, Dict[str, Tuple[float, float, int, float]]] = field(default_factory=dict)
    questions: List[str] = field(default_factory=list)
    reach: Dict[str, Tuple[float, float]] = field(default_factory=dict)  # quiet end, high end
    middle: Dict[str, float] = field(default_factory=dict)
    reach_known: int = 0  # access records the normal was learned from
    far_share: float = 0.0  # how often this team already had a much busier day, never taken as zero
    checks: Tuple[int, int] = (0, 0)  # items released unchecked, and items where this was known

    def to_dict(self) -> Dict:
        """Averages and counts only: no record is kept."""
        return {"by_pattern": {p.value: {k: list(v) for k, v in kinds.items()} for p, kinds in self.by_pattern.items()},
                "steady": {p.value: {k: list(v) for k, v in kinds.items()} for p, kinds in self.steady.items()},
                "questions": self.questions, "reach": {k: list(v) for k, v in self.reach.items()},
                "middle": self.middle, "reach_known": self.reach_known, "far_share": self.far_share,
                "checks": list(self.checks)}

    @classmethod
    def from_dict(cls, d: Dict) -> "OwnNormal":
        return cls(by_pattern={P(p): {k: tuple(v) for k, v in kinds.items()} for p, kinds in d["by_pattern"].items()},
                   # a normal taught before repair R-003 has no "steady" part: the first way still works
                   steady={P(p): {k: tuple(v) for k, v in kinds.items()} for p, kinds in d.get("steady", {}).items()},
                   questions=list(d["questions"]), reach={k: tuple(v) for k, v in d["reach"].items()},
                   middle=dict(d["middle"]), reach_known=d["reach_known"], far_share=d["far_share"],
                   checks=tuple(d.get("checks", (0, 0))))

    @classmethod
    def learn(cls, signals: List[ProcessedSignal]) -> "OwnNormal":
        me = cls()
        for pattern in P:
            kinds = {}
            for kind, vals in _strengths(signals, pattern).items():
                if len(vals) >= MIN_NORMAL:
                    kinds[kind] = (float(np.mean(vals)), float(np.std(vals)), len(vals))
                    if np.mean(vals) >= ALREADY_HIGH:
                        me.questions.append(f"{pattern.value}: this is already common in the {kind.replace('_', ' ')} records used as normal. Is it proper here?")
            me.by_pattern[pattern] = kinds
            me.steady[pattern] = {}
            for kind, pairs in _known_and_seen(signals, pattern).items():
                if len(pairs) >= MIN_KNOWN:
                    full = min(max(k for k, _ in pairs), 1.0)
                    x = [min(t / k * full, 1.0) for k, t in pairs]
                    me.steady[pattern][kind] = (float(sum(x)), float(sum(v * v for v in x)), len(x), full)
        for key in REACH:
            vals = _reach(signals, key)
            me.reach_known = max(me.reach_known, len(vals))
            if len(vals) >= MIN_NORMAL:
                me.middle[key] = float(np.median(vals))
                me.reach[key] = (float(np.percentile(vals, 10)), float(np.percentile(vals, 90)))
        me.checks = _checks(signals)
        far, seen = me._far_days(signals)
        me.far_share = (far + 1) / (seen + 2)
        return me

    def _far_days(self, signals: List[ProcessedSignal]) -> Tuple[int, int]:
        """Days far above this team's usual, and days looked at."""
        days = [self._times_above(s) for s in signals if s.signal_type.value == "access_log"]
        return sum(t >= FAR_ABOVE for t in days), len(days)

    def _more_far_days(self, signals: List[ProcessedSignal]) -> int:
        """The number of far days, if this team's own past would seldom give so many; otherwise 0."""
        far, n = self._far_days(signals)
        p = self.far_share
        chance = 1 - sum(comb(n, k) * p**k * (1 - p) ** (n - k) for k in range(far))
        return far if far >= MIN_FAR_DAYS and chance <= SELDOM else 0

    def not_enough(self, signals: List[ProcessedSignal]) -> str:
        """Said when there are too few access records to judge, so that silence is never read as "all is well"."""
        recent = max((len(_reach(signals, k)) for k in self.reach), default=0)
        seen = f"{self.reach_known} earlier and {recent or len([s for s in signals if s.signal_type.value == 'access_log'])} recent"
        if self.reach and recent >= MIN_RECENT:
            if not self._too_few(signals):
                return ""
            return f"This is only an early look. I have too few records to know what is usual for this team ({seen} access records). This does not mean all is well."
        return f"I don't know enough yet to judge how many records this team opens ({seen} access records). This does not mean all is well."

    def _team_wide(self, signals: List[ProcessedSignal]) -> List[str]:
        """Measures where the whole team rose together, not only some records."""
        out = []
        for key, (quiet, _) in self.reach.items():
            vals = _reach(signals, key)
            if len(vals) >= MIN_RECENT and np.percentile(vals, 10) > TEAM_WIDE * max(quiet, 1) \
                    and np.median(vals) > TEAM_WIDE * max(self.middle[key], 1):
                out.append(key)
        return out

    def ask_owner(self, signals: List[ProcessedSignal]) -> List[str]:
        """What the records alone cannot settle, so the owner is asked."""
        if FAR_ABOVE == float("inf"):
            return []
        days = self._more_far_days(signals)
        if self._too_few(signals):
            # One busier day is ordinary; one far day, or several busier ones, is worth a question
            if days or any(self._times_above(s) >= FAR_ONE_DAY for s in signals if s.signal_type.value == "access_log"):
                return ["More records were opened than usual, but there are too few days to judge. Is there a work reason for it?"]
            return []
        moved = self._team_wide(signals)
        if moved:
            return [f"The whole team is opening far more {REACH[moved[0]]} than usual. Is this a busy period, or is there no work reason for it?"]
        if days and not self._extreme(signals):
            return [f"On {days} days, more records than usual were opened. Is there a work reason for it?"]
        return []

    def _times_above(self, s: ProcessedSignal) -> float:
        return max([(s.features.get(k) or 0) / max(high, 1) for k, (_, high) in self.reach.items()], default=0)

    def _extreme(self, signals: List[ProcessedSignal]) -> List[ProcessedSignal]:
        """Days so far beyond this team's usual that a person should look, even at one."""
        if FAR_ABOVE == float("inf") or self._too_few(signals):
            return []
        return self._beyond(signals, self._team_wide(signals))

    def _beyond(self, signals: List[ProcessedSignal], moved: Tuple[str, ...] = ()) -> List[ProcessedSignal]:
        return [s for s in signals if s.signal_type.value == "access_log" and any(
            (s.features.get(k) or 0) > EXTREME[k] * max(high, 1) for k, (_, high) in self.reach.items() if k not in moved)]

    def _too_few(self, signals: List[ProcessedSignal]) -> bool:
        return self.reach_known < FEW_NORMAL or max((len(_reach(signals, k)) for k in REACH), default=0) < FEW_RECENT

    def _steady_rise(self, signals: List[ProcessedSignal], pattern: P) -> Tuple[float, float, str] | None:
        """A mild sign that is too steady to be chance: (certainty, rise, kind of record)."""
        rises = []
        for kind, pairs in _known_and_seen(signals, pattern).items():
            known = self.steady.get(pattern, {}).get(kind)
            if known is None or len(pairs) < MIN_RECENT:
                continue
            total, squares, n, full = known
            m = n + NEVER_ZERO
            mean = (total + NEVER_ZERO * full) / m
            var = max((squares + NEVER_ZERO * full * full) / m - mean * mean, 0.05 ** 2)
            change = float(np.mean([min(t / k * full, 1.0) for k, t in pairs])) - mean
            rises.append((change / float(np.sqrt(var * (1 / len(pairs) + 1 / n))), change, kind))
        if not rises:
            return None
        best = max(rises)
        if best[0] >= STEADY_Z and best[1] >= STEADY_CHANGE:
            return best
        together = sum(z for z, _, _ in rises) / float(np.sqrt(len(rises)))
        if len(rises) > 1 and together >= STEADY_Z_ALL and min(c for _, c, _ in rises) >= STEADY_CHANGE_ALL:
            return (together, best[1], best[2])
        return None

    def _checks_skipped(self, signals: List[ProcessedSignal]) -> Tuple[float, float, str] | None:
        """More items than usual released without the required check: (certainty, rise, words)."""
        (was, n), (now, m) = self.checks, _checks(signals)
        if n < CHECKS_KNOWN or m < CHECKS_KNOWN:
            return None
        usual, recent = (was + NEVER_ZERO) / (n + 2 * NEVER_ZERO), now / m
        both = (was + now + NEVER_ZERO) / (n + m + 2 * NEVER_ZERO)
        rise = recent - usual
        z = rise / float(np.sqrt(max(both * (1 - both), 1e-9) * (1 / n + 1 / m)))
        if rise < CHECKS_RISE or recent < CHECKS_TIMES * usual or z < CHECKS_Z:
            return None
        words = f"{recent:.0%} of items were released without the required check. This team's usual is {was / n:.0%}."
        if recent >= CHECKS_GONE:
            words += " Has an approved automatic check taken over? If so, please record it."
        return z, rise, words

    def compare(self, signals: List[ProcessedSignal]) -> List[DriftClassification]:
        found = []
        extreme = self._extreme(signals)

        for pattern in P:
            best = None
            for kind, vals in _strengths(signals, pattern).items():
                known = self.by_pattern[pattern].get(kind)
                if known is None or len(vals) < MIN_RECENT:
                    continue
                mean, sd, n = known
                change = float(np.mean(vals)) - mean
                # 0.10 keeps a perfectly tidy normal from making every small thing alarming
                z = change / (max(sd, 0.10) * np.sqrt(1 / len(vals) + 1 / n))
                if change >= MIN_CHANGE and z >= MIN_Z and (best is None or z > best[0]):
                    best = (z, change, kind)
            if best is None:
                best = self._steady_rise(signals, pattern)
            if best is None and pattern is P.HOARDING and extreme:
                # One day disappears in a team's average, so it is told by itself
                found.append(DriftClassification(
                    pattern=pattern, confidence=0.5, severity=Severity(3),
                    signals_used=[s.id for s in extreme[:20]],
                    nist_controls_at_risk=list(DRIFT_PATTERNS[pattern].nist_controls_at_risk),
                    temporal_weight=1.0,
                    reasoning=f"{len(extreme)} day(s) with records opened far beyond this team's usual. A person should look before anything is concluded.",
                    requires_human_review=True,
                ))
            skipped = self._checks_skipped(signals) if pattern is P.HURRY else None
            if skipped and (best is None or skipped[1] >= CHECKS_GONE):
                z, change, words = skipped
                found.append(DriftClassification(
                    pattern=pattern, confidence=round(float(min(0.4 + 0.08 * (z - CHECKS_Z) + change, 1.0)), 4),
                    severity=Severity(4 if change >= .6 else 3 if change >= .15 else 2),
                    signals_used=[s.id for s in signals if s.features.get("validation_complete") is False][:20],
                    nist_controls_at_risk=list(DRIFT_PATTERNS[pattern].nist_controls_at_risk),
                    temporal_weight=1.0, reasoning=words, requires_human_review=True,
                ))
                continue
            if best is None:
                continue
            z, change, kind = best
            recent = [s for s in signals if s.signal_type.value == kind]
            rates = [(sum(test(s.features) for s in recent) / len(recent), text) for _, text, test in INDICATORS[pattern]]
            reasons = list(dict.fromkeys(t for r, t in sorted(rates, key=lambda x: -x[0]) if r > 0))[:3]
            confidence = float(min(0.4 + 0.08 * (z - MIN_Z) + change, 1.0))
            severity = 4 if change >= .6 else 3 if change >= .3 else 2
            found.append(DriftClassification(
                pattern=pattern, confidence=round(confidence, 4), severity=Severity(severity),
                signals_used=[s.id for s in recent[:20]],
                nist_controls_at_risk=list(DRIFT_PATTERNS[pattern].nist_controls_at_risk),
                temporal_weight=1.0,
                reasoning=f"More than this team's own normal in {kind.replace('_', ' ')} records: " + "; ".join(reasons),
                requires_human_review=confidence < 0.70,
            ))
        return sorted(found, key=lambda c: c.confidence, reverse=True)
