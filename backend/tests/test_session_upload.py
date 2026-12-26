"""Supplementary regression checks for the G4.3 local application."""
from io import BytesIO
from zipfile import ZipFile

import pytest

from app.security import COOKIE
from app.services import importer
from conftest import login, register


def test_web_cookie_logout(client):
    headers = {"X-MovieRec": "web"}
    form = {"username": "cookieqa", "email": "cookieqa@test.local", "password": "sample123"}
    response = client.post("/api/auth/register", headers=headers, json=form)
    assert response.status_code == 201
    token = response.cookies[COOKIE]
    try:
        assert not response.json().get("access_token")
        cookie = response.headers["set-cookie"].lower()
        assert "httponly" in cookie and "samesite=strict" in cookie and "path=/api" in cookie
        assert client.get("/api/auth/me").json()["username"] == form["username"]
        assert client.post("/api/auth/logout").status_code == 403
        assert client.post("/api/auth/logout", headers=headers).status_code == 204
        assert client.get("/api/auth/me", headers={"Authorization": "Bearer " + token}).status_code == 401
    finally:
        client.cookies.clear()


def test_password_change_expires_sessions(client):
    h = register(client, "pwqa")
    data = {"current_password": "secret123", "new_password": "changed123"}
    assert client.put("/api/auth/me", headers=h, json=data).status_code == 200
    assert client.get("/api/auth/me", headers=h).status_code == 401
    assert login(client, "pwqa", data["new_password"])


def test_login_cooldown_and_expiry(client, monkeypatch):
    from app import security
    start = security.monotonic()
    form = {"username": "cooldownqa", "password": "invalid"}
    for _ in range(5):
        assert client.post("/api/auth/login", data=form).status_code == 401
    response = client.post("/api/auth/login", data=form)
    assert response.status_code == 429 and int(response.headers["retry-after"]) > 0
    monkeypatch.setattr(security, "monotonic", lambda: start + 310)
    assert client.post("/api/auth/login", data=form).status_code == 401


def test_api_headers_origin_and_redaction(client):
    res = client.get("/api/health")
    assert res.headers["x-content-type-options"] == "nosniff"
    assert res.headers["cache-control"] == "no-store"
    assert client.post("/api/auth/logout", headers={"origin": "https://example.org"}).status_code == 403
    res = client.post("/api/auth/register", json={"password": "z7!q"})
    assert res.status_code == 422 and "z7!q" not in res.text


def archive(*extra):
    data = BytesIO()
    with ZipFile(data, "w") as z:
        for name in ("ml/movies.csv", "ml/ratings.csv", *extra):
            z.writestr(name, "movieId,title,genres")
    data.seek(0)
    return data


def test_import_files_allowlist(tmp_path):
    dest = importer.store_upload(archive("ml/notes.txt"), tmp_path)
    assert sorted(p.name for p in dest.iterdir()) == ["movies.csv", "ratings.csv"]


def test_import_upload_limit(tmp_path, monkeypatch):
    monkeypatch.setattr(importer, "MAX_ZIP", 10)
    with pytest.raises(ValueError):
        importer.store_upload(archive(), tmp_path)
    assert not list(tmp_path.iterdir())


def test_import_expanded_limit(tmp_path, monkeypatch):
    monkeypatch.setattr(importer, "MAX_EXPANDED", 10)
    with pytest.raises(ValueError):
        importer.store_upload(archive(), tmp_path)
    assert not list(tmp_path.iterdir())


def test_import_entry_limit(tmp_path, monkeypatch):
    monkeypatch.setattr(importer, "MAX_ENTRIES", 2)
    with pytest.raises(ValueError):
        importer.store_upload(archive("ml/links.csv"), tmp_path)
    assert not list(tmp_path.iterdir())
