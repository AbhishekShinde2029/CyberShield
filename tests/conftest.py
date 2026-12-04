"""Shared pytest fixtures and helpers for CyberShield test suite."""
from __future__ import annotations

import re
import secrets
import pytest

from cybershield import create_app


@pytest.fixture()
def app(tmp_path):
    db_file = tmp_path / "test_cybershield.db"
    application = create_app({
        "TESTING": True,
        "DATABASE_PATH": str(db_file),
        "SECRET_KEY": secrets.token_urlsafe(32),
        "DEFAULT_ADMIN_EMAIL": "coordinator@example.test",
        "DEFAULT_ADMIN_PASSWORD": secrets.token_urlsafe(16),
    })
    yield application


@pytest.fixture()
def client(app):
    return app.test_client()


def get_csrf_from_html(html: str) -> str:
    match = re.search(r'<meta\s+name="csrf-token"\s+content="([^"]+)"', html)
    assert match, "CSRF meta tag not found in HTML"
    return match.group(1)


def register_and_login(client, email: str, password: str = "SafePass@2026", name: str = "Test Learner", alias: str = ""):
    page = client.get("/auth")
    csrf = get_csrf_from_html(page.get_data(as_text=True))
    resp = client.post(
        "/register",
        data={
            "csrf_token": csrf,
            "name": name,
            "email": email,
            "password": password,
            "pseudonym": alias,
            "preferred_language": "en",
        },
        follow_redirects=False,
    )
    assert resp.status_code in (302, 200)
    return csrf


def login_admin(client, app):
    page = client.get("/auth")
    csrf = get_csrf_from_html(page.get_data(as_text=True))
    resp = client.post(
        "/login",
        data={
            "csrf_token": csrf,
            "email": app.config["DEFAULT_ADMIN_EMAIL"],
            "password": app.config["DEFAULT_ADMIN_PASSWORD"],
        },
        follow_redirects=False,
    )
    assert resp.status_code == 302
    # Refresh CSRF token bound to session
    home = client.get("/")
    return get_csrf_from_html(home.get_data(as_text=True))
