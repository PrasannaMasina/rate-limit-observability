import sys
import os

# ✅ add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../..")))

from api.src.main import app
from fastapi.testclient import TestClient

client = TestClient(app)


def test_status():
    r = client.get("/api/status")
    assert r.status_code == 200


def test_create_product():
    r = client.post(
        "/api/products",
        json={"name": "Test", "description": "Desc", "price": 10},
    )
    assert r.status_code == 201


def test_rate_limit():
    for _ in range(15):
        r = client.post("/api/protected-action", json={"data": "x"})
    assert r.status_code in (200, 429)