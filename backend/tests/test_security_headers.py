"""Security header middleware integration tests."""
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_security_headers_on_health_and_api():
    health = client.get("/health")
    assert health.status_code == 200
    assert health.headers.get("x-content-type-options") == "nosniff"
    assert health.headers.get("x-frame-options") == "DENY"
    assert health.headers.get("referrer-policy") == "strict-origin-when-cross-origin"

    api_res = client.post("/api/chat", json={"message": "", "session_id": "sec-test"})
    assert api_res.headers.get("cache-control") == "no-store"
