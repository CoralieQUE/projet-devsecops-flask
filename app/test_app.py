from app import app


def test_index():
    res = app.test_client().get("/")
    assert res.status_code == 200
    assert res.get_json()["message"] == "Hello from Flask via Argo CD"


def test_healthz():
    res = app.test_client().get("/healthz")
    assert res.status_code == 200
    assert res.get_json() == {"status": "ok"}


def test_info():
    res = app.test_client().get("/info")
    assert res.status_code == 200
    assert res.get_json() == {"app": "flask-demo", "status": "running"}


def test_index_custom_version(monkeypatch):
    monkeypatch.setenv("APP_VERSION", "1.0.0")
    res = app.test_client().get("/")
    assert res.status_code == 200
    assert res.get_json()["version"] == "1.0.0"
