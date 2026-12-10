"""Tests for the dependency & SDK mapper API."""
import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

from app.deps import get_current_user_id
from app.routers import dependencies as dep


@pytest.fixture()
def client():
    app = FastAPI()
    app.include_router(dep.router)
    app.dependency_overrides[get_current_user_id] = lambda: "user-1"
    return TestClient(app)


def test_catalog_requires_auth_and_lists_formats(client):
    data = client.get("/dependencies/catalog").json()
    assert "package.json" in data["supported_manifest_formats"]
    assert "requirements.txt" in data["supported_manifest_formats"]
    assert "go.mod" in data["supported_manifest_formats"]
    assert any(p["package"] == "stripe" for p in data["cataloged_sdks"])


def test_analyze_three_formats(client):
    res = client.post("/dependencies/analyze", json={"files": [
        {"path": "package.json", "content": '{"dependencies": {"stripe": "^17.5.0", "axios": "^1.7.0"}}'},
        {"path": "requirements.txt", "content": "openai>=1.0.0\n"},
        {"path": "go.mod", "content": "module x\n\nrequire github.com/stripe/stripe-go/v72 v72.20.0\n"},
    ]})
    assert res.status_code == 200
    data = res.json()
    assert data["files_parsed"] == ["go.mod", "package.json", "requirements.txt"]
    packages = {(s["package"], s["ecosystem"]) for s in data["sdks"]}
    assert ("stripe", "npm") in packages
    assert ("openai", "pip") in packages
    assert ("github.com/stripe/stripe-go", "gomod") in packages
    stripe_npm = next(s for s in data["sdks"] if s["package"] == "stripe" and s["ecosystem"] == "npm")
    assert stripe_npm["status"] == "outdated"
    assert stripe_npm["confidence"] == "high"
    assert "Exact SDK package" in stripe_npm["evidence"]
    openai = next(s for s in data["sdks"] if s["package"] == "openai")
    assert openai["status"] == "unknown_latest"
    assert openai["latest_known_major"] is None
    assert any(u["package"] == "axios" for u in data["unsupported"])
    assert data["summary"]["outdated"] >= 1


def test_unsupported_manifest_rejected(client):
    res = client.post("/dependencies/analyze", json={"files": [
        {"path": "src/app.py", "content": "print(1)"},
    ]})
    assert res.status_code == 400


def test_mixed_supported_and_unsupported(client):
    res = client.post("/dependencies/analyze", json={"files": [
        {"path": "package.json", "content": '{"dependencies": {"stripe": "18.0.0"}}'},
        {"path": "Cargo.toml", "content": "[dependencies]"},
    ]})
    data = res.json()
    assert data["files_parsed"] == ["package.json"]
    assert data["files_rejected"][0]["path"] == "Cargo.toml"


def test_malformed_manifest_is_safe(client):
    res = client.post("/dependencies/analyze", json={"files": [
        {"path": "package.json", "content": "{not json"},
    ]})
    assert res.status_code == 200
    data = res.json()
    assert data["sdks"] == []
    assert data["summary"]["sdk_matches"] == 0


def test_file_limit_enforced(client):
    files = [{"path": f"package.json", "content": "{}"} for _ in range(11)]
    res = client.post("/dependencies/analyze", json={"files": files})
    assert res.status_code == 422


def test_duplicate_manifest_name_rejected(client):
    res = client.post("/dependencies/analyze", json={"files": [
        {"path": "a/package.json", "content": '{"dependencies": {"stripe": "18.0.0"}}'},
        {"path": "b/package.json", "content": '{"dependencies": {"openai": "5.0.0"}}'},
    ]})
    data = res.json()
    assert len(data["files_rejected"]) == 1
    assert "Duplicate" in data["files_rejected"][0]["reason"]
