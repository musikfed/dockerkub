from fastapi.testclient import TestClient
from control.app import app

def test_health():
    r=TestClient(app).get("/api/health")
    assert r.status_code == 200 and r.json()["ok"]

def test_status_is_transparent():
    r=TestClient(app).get("/api/status")
    assert r.status_code == 200
    assert r.json()["mode"] == "prototype"
    assert all(n["status"] == "not-connected" for n in r.json()["nodes"])
