"""DriftGuard reads teams, not people. The part that scored individuals must stay off."""
import re

import pytest
from fastapi.testclient import TestClient

from api.routes.ai_breach import router
from config.settings import settings
from main import app

ROUTES = [(m, r.path) for r in router.routes for m in sorted(r.methods)]


@pytest.fixture(scope="module")
def client():
    with TestClient(app) as c:
        yield c


def test_there_are_routes_to_check():
    assert len(ROUTES) > 30


@pytest.mark.parametrize("method,path", ROUTES)
def test_every_route_is_off(client, method, path):
    url = settings.api_prefix + re.sub(r"{[^}]+}", "x", path)
    r = client.request(method, url, json={} if method in ("POST", "PUT") else None)
    assert r.status_code == 501
    assert "does not mean all is well" in r.json()["detail"]


def test_a_person_is_not_stored(client):
    from api.routes import ai_breach
    who = "invented.person@example.invalid"
    r = client.post(settings.api_prefix + "/ai-breach/ingest", json={"actor_id": who, "risk_score": 95})
    assert r.status_code == 501
    assert who not in repr(vars(ai_breach._REALTIME))


def test_the_browser_collector_is_off(client):
    assert client.get("/static/driftguard-collector.js").status_code == 501
