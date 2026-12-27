"""R-002: the team check, through the app's own routes. Invented records only."""
import json
import random

import pytest
from fastapi.testclient import TestClient

from api.middleware.auth import get_current_user
from main import app
from models import User, UserRole

ROLE = {"now": UserRole.ADMIN}


@pytest.fixture()
def client():
    before = dict(app.dependency_overrides)
    app.dependency_overrides[get_current_user] = lambda: User(email="t@driftguard.local", full_name="T", role=ROLE["now"], organization="T")
    ROLE["now"] = UserRole.ADMIN
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()
    app.dependency_overrides.update(before)


def approvals(n, hours, seed=1):
    r = random.Random(seed)
    return json.dumps([{"signal_type": "approval_workflow", "data": {"approval_window_hours": r.uniform(*hours)}} for _ in range(n)])


def name():
    return f"team-{random.random()}"


def test_without_a_normal_nothing_is_judged(client):
    x = client.post("/api/v1/teams/check", json={"team": name(), "records": approvals(20, (.1, .3))}).json()
    assert x["compared"] is False and x["alerts"] == [] and "does not mean all is well" in x["note"]


def test_teach_check_and_restart(client):
    t = name()
    assert client.post("/api/v1/teams/normal", json={"team": t, "records": approvals(40, (6, 24))}).status_code == 200
    calm = client.post("/api/v1/teams/check", json={"team": t, "records": approvals(20, (6, 24), 2)}).json()
    rushed = {"team": t, "records": approvals(20, (.1, .4), 3)}
    first = client.post("/api/v1/teams/check", json=rushed).json()
    assert calm["compared"] and calm["alerts"] == []
    assert [a["pattern"] for a in first["alerts"]] == ["Hurry"]
    with TestClient(app) as again:  # the app starts afresh
        assert again.post("/api/v1/teams/check", json=rushed).json()["alerts"] == first["alerts"]


def test_who_may_teach_and_replace(client):
    t, body = name(), approvals(40, (6, 24))
    for role in (UserRole.VIEWER, UserRole.COMPLIANCE_OFFICER):
        ROLE["now"] = role
        assert client.post("/api/v1/teams/normal", json={"team": t, "records": body}).status_code == 403
    ROLE["now"] = UserRole.ADMIN
    assert client.post("/api/v1/teams/normal", json={"team": t, "records": body}).status_code == 200
    assert client.post("/api/v1/teams/normal", json={"team": t, "records": body}).status_code == 409
    assert client.post("/api/v1/teams/normal", json={"team": t, "records": body, "replace": True}).status_code == 200


def test_unread_and_uncompared_are_listed(client):
    t = name()
    mixed = json.loads(approvals(40, (6, 24))) + [{"signal_type": "nonsense"}, {"x": 1}]
    x = client.post("/api/v1/teams/normal", json={"team": t, "records": json.dumps(mixed)}).json()
    assert x["unread"] == 2
    recent = json.loads(approvals(10, (6, 24))) + [{"signal_type": "training_completion", "data": {"completion_rate": .9}}] * 5
    y = client.post("/api/v1/teams/check", json={"team": t, "records": json.dumps(recent)}).json()
    assert list(y["not_compared"]) == ["training_completion"]
    assert client.post("/api/v1/teams/normal", json={"team": name(), "records": approvals(5, (6, 24))}).status_code == 422
    assert client.post("/api/v1/teams/normal", json={"team": name(), "records": "[{"}).status_code == 422


def test_csv_and_a_question_reach_the_owner(client):
    t = name()
    def table(counts): return "signal_type,access_count,unique_resources,role_match\n" + "\n".join(f"access_log,{c},{c},true" for c in counts)
    usual = [20, 22, 24, 26, 28, 30] * 5
    assert client.post("/api/v1/teams/normal", json={"team": t, "records": table(usual)}).status_code == 200
    x = client.post("/api/v1/teams/check", json={"team": t, "records": table([22, 25, 80, 85, 90, 24, 26, 28, 21, 23])}).json()
    assert x["alerts"] == [] and "work reason" in x["questions"][0]
