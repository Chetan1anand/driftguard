"""Team check: the owner teaches one team's normal, then checks recent records against it."""
from __future__ import annotations

import csv
import io
import json
from collections import Counter
from datetime import datetime
from typing import Any, Dict, List, Tuple

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field

from api.middleware.auth import get_current_user, require_role
from api.routes.signals import BatchSignalInput, SignalInput, ingest_batch
from models import AuditAction, RawSignal, SignalType, User, UserRole
from pipeline.own_normal import MIN_NORMAL, MIN_RECENT, OwnNormal

router = APIRouter(prefix="/teams", tags=["Team check"])

KINDS = {t.value for t in SignalType if t is not SignalType.CUSTOM}
MAX_RECORDS = 20_000


class TeamRecords(BaseModel):
    team: str = Field(min_length=1, max_length=100)
    records: str  # JSON list, or CSV with a header row
    replace: bool = False


def _value(text: Any) -> Any:
    if not isinstance(text, str):
        return text
    low = text.strip().lower()
    if low in ("true", "false"):
        return low == "true"
    for kind in (int, float):
        try:
            return kind(low)
        except ValueError:
            pass
    return text


def read_records(text: str) -> Tuple[List[SignalInput], List[str]]:
    """Records that name their own kind. Nothing is guessed: what cannot be read is listed."""
    text = text.strip()
    try:
        rows = json.loads(text) if text[:1] in "[{" else list(csv.DictReader(io.StringIO(text)))
    except json.JSONDecodeError as e:
        raise HTTPException(status_code=422, detail=f"This is not valid JSON: {e.msg}, line {e.lineno}.")
    rows = rows if isinstance(rows, list) else [rows]
    if len(rows) > MAX_RECORDS:
        raise HTTPException(status_code=413, detail=f"Please send {MAX_RECORDS:,} records or fewer at a time.")
    good, bad = [], []
    for i, row in enumerate(rows, 1):
        kind = row.get("signal_type") if isinstance(row, dict) else None
        if kind not in KINDS:
            bad.append(f"Record {i}: no known signal_type")
            continue
        data = row.get("data") if isinstance(row.get("data"), dict) else {k: v for k, v in row.items() if k not in ("signal_type", "timestamp", "source")}
        data = {k: _value(v) for k, v in data.items() if k and v not in (None, "")}
        when = row.get("timestamp") or None
        try:
            when = datetime.fromisoformat(str(when).replace("Z", "+00:00")) if when else None
        except ValueError:
            bad.append(f"Record {i}: the date could not be read")
            continue
        good.append(SignalInput(signal_type=kind, source=str(row.get("source") or "team_check"), timestamp=when, data=data))
    if not good:
        raise HTTPException(status_code=422, detail="No records could be read. Each one needs a signal_type: " + ", ".join(sorted(KINDS)) + ".")
    return good, bad


def _unread(bad: List[str]) -> Dict:
    return {"unread": len(bad), "unread_examples": bad[:5]}


@router.get("/normals")
async def list_normals(user: User = Depends(get_current_user)):
    """Teams whose normal has been taught, and when."""
    from main import app_state
    return {"teams": await app_state.persistence.list_team_normals()}


@router.post("/normal")
async def teach_normal(body: TeamRecords, user: User = Depends(require_role(UserRole.ADMIN, UserRole.CISO))):
    """Teach one team's normal from a period its owner chose. It then stays fixed."""
    from main import app_state
    team = body.team.strip()
    if not team:
        raise HTTPException(status_code=422, detail="Please name the team.")
    if team in app_state.pipeline._normals and not body.replace:
        raise HTTPException(status_code=409, detail="This team already has a normal. Teaching a new one replaces it, and any drift in the new records would then look normal. Please confirm.")
    records, bad = read_records(body.records)
    raw = [RawSignal(signal_type=SignalType(s.signal_type), source=s.source, timestamp=s.timestamp or datetime.utcnow(), data=s.data) for s in records]
    counts = Counter(s.signal_type for s in records)
    learned = {k: n for k, n in counts.items() if n >= MIN_NORMAL}
    if not learned:
        raise HTTPException(status_code=422, detail=f"Not enough to learn from. At least {MIN_NORMAL} records of one kind are needed; more is better.")
    before = app_state.pipeline._normals.get(team)
    questions = app_state.pipeline.learn_normal(raw, team)
    try:
        await app_state.persistence.save_team_normal(team, app_state.pipeline._normals[team].to_dict(), learned, user.email)
    except Exception:
        # Never leave a normal in use that would vanish at the next restart
        if before is None:
            app_state.pipeline._normals.pop(team, None)
        else:
            app_state.pipeline._normals[team] = before
        raise HTTPException(status_code=500, detail="The normal could not be saved, so nothing was changed.")
    app_state.audit_logger.log(AuditAction.SYSTEM_CONFIG_CHANGED, actor=user.email, resource_type="team_normal",
                               details={"team": team, "records": len(records), "replaced": before is not None})
    return {"team": team, "records": len(records), "learned": learned,
            "too_few": {k: n for k, n in counts.items() if n < MIN_NORMAL}, "questions": questions, **_unread(bad)}


@router.post("/check")
async def check_team(body: TeamRecords, user: User = Depends(require_role(
        UserRole.ADMIN, UserRole.CISO, UserRole.NI_ARCHITECT, UserRole.COMPLIANCE_OFFICER))):
    """Compare recent records with the team's own normal. Without one, nothing is judged."""
    from main import app_state
    team = body.team.strip()
    normal: OwnNormal | None = app_state.pipeline._normals.get(team)
    records, bad = read_records(body.records)
    if normal is None:
        return {"team": team, "compared": False, "alerts": [], "questions": [], "not_compared": {},
                "note": "I don't know this team's normal yet, so I have not judged these records. This does not mean all is well.",
                "records": len(records), **_unread(bad)}
    result = await ingest_batch(BatchSignalInput(signals=records, team_id=team), user)
    report, counts = result["report"], Counter(s.signal_type for s in records)
    known = {k for kinds in normal.by_pattern.values() for k in kinds}
    skipped = {k: ("no normal was learned for this kind" if k not in known else f"fewer than {MIN_RECENT} recent records")
               for k, n in counts.items() if k not in known or n < MIN_RECENT}
    compared = len(skipped) < len(counts)
    note = report["metadata"].get("not_enough") if "access_log" in counts else ""
    if not compared:
        note = "I don't know enough yet to judge these records. This does not mean all is well."
    return {"team": team, "compared": compared, "records": len(records),
            "alerts": [{"pattern": c["pattern"], "why": c["reasoning"], "severity": c["severity"]} for c in report["active_patterns"]],
            "questions": report["metadata"].get("questions", []), "note": note or "", "not_compared": skipped, **_unread(bad)}
