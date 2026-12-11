from app.api.routes import health as health_module
from app.core.config import Settings


def test_health_ok_default_version(client, monkeypatch):
    monkeypatch.delenv("APP_VERSION", raising=False)
    monkeypatch.setattr(health_module, "get_settings", lambda: Settings(_env_file=None))
    resp = client.get("/api/health")
    assert resp.status_code == 200
    assert resp.json() == {"status": "ok", "version": "dev"}


def test_health_reports_configured_version(client, monkeypatch):
    monkeypatch.setattr(
        health_module, "get_settings", lambda: Settings(_env_file=None, app_version="1.2.3")
    )
    resp = client.get("/api/health")
    assert resp.json() == {"status": "ok", "version": "1.2.3"}
