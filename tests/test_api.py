"""API tests for OpsMind AI."""

from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["name"] == "OpsMind AI"


def test_health():
    response = client.get("/health")
    assert response.status_code == 200

    data = response.json()
    assert data["status"] == "healthy"
    assert data["service"] == "opsmind-ai"


def test_system_info():
    response = client.get("/api/v1/system/info")
    assert response.status_code == 200

    data = response.json()

    assert "hostname" in data
    assert "timestamp" in data
    assert "cpu" in data
    assert "memory" in data
    assert "disk" in data
    assert "network" in data
    assert "uptime_seconds" in data


def test_cpu_metrics():
    data = client.get("/api/v1/system/info").json()

    assert data["cpu"]["logical_cores"] > 0
    assert 0 <= data["cpu"]["usage_percent"] <= 100


def test_memory_metrics():
    data = client.get("/api/v1/system/info").json()

    assert data["memory"]["total_gb"] > 0
    assert 0 <= data["memory"]["used_percent"] <= 100


def test_disk_metrics():
    data = client.get("/api/v1/system/info").json()

    assert data["disk"]["total_gb"] > 0
    assert 0 <= data["disk"]["used_percent"] <= 100


def test_openapi():
    response = client.get("/openapi.json")
    assert response.status_code == 200
    assert response.json()["info"]["title"] == "OpsMind AI"
