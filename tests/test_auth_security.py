"""Security, authentication, CSRF, RBAC, and ethical input tests."""
from __future__ import annotations

from cybershield.db import get_db
from tests.conftest import get_csrf_from_html, login_admin, register_and_login


def test_registration_hashes_password_and_forces_learner_role(app, client):
    page = client.get("/auth")
    csrf = get_csrf_from_html(page.get_data(as_text=True))

    resp = client.post(
        "/register",
        data={
            "csrf_token": csrf,
            "name": "Asha Devi",
            "email": "asha@example.com",
            "password": "StrongPassword!99",
            "role": "admin",  # Attempt privilege escalation
            "preferred_language": "hi",
        },
        follow_redirects=False,
    )
    assert resp.status_code == 302

    with app.app_context():
        db = get_db()
        row = db.execute("SELECT role, password_hash, pseudonym FROM users WHERE email = ?", ("asha@example.com",)).fetchone()
        assert row is not None
        assert row["role"] == "learner"
        assert row["password_hash"] != "StrongPassword!99"
        assert "scrypt:" in row["password_hash"] or "pbkdf2:" in row["password_hash"]
        assert row["pseudonym"]


def test_csrf_enforced_on_mutations(client):
    resp_reg = client.post(
        "/register",
        data={"name": "NoCsrf", "email": "nocsrf@example.com", "password": "Password123"},
    )
    assert resp_reg.status_code == 403

    resp_api = client.post("/api/assistant", json={"question": "1930"})
    assert resp_api.status_code == 403


def test_admin_routes_require_admin_role(app, client):
    # Unauthenticated redirect / 401
    assert client.get("/admin").status_code == 302
    assert client.get("/api/admin/analytics").status_code == 401

    # Learner cannot access admin
    register_and_login(client, "learner1@example.com")
    assert client.get("/admin").status_code == 403
    assert client.get("/api/admin/analytics").status_code == 403

    # Admin can access
    csrf = get_csrf_from_html(client.get("/").get_data(as_text=True))
    client.post("/logout", data={"csrf_token": csrf})
    login_admin(client, app)
    assert client.get("/admin").status_code == 200
    assert client.get("/api/admin/analytics").status_code == 200


def test_blocks_sensitive_credential_patterns_and_escapes_xss(client):
    csrf = get_csrf_from_html(client.get("/").get_data(as_text=True))
    # 12-digit Aadhaar-like number rejected in app checker
    resp = client.post(
        "/api/app-checker/analyze",
        headers={"X-CSRF-Token": csrf},
        json={"app_name": "123456789012", "developer": "Test"},
    )
    assert resp.status_code == 400

    # XSS in feedback comment is rejected/escaped and never rendered raw
    register_and_login(client, "xss@example.com", name="<script>alert(1)</script>", alias="SafeAlias99")
    home_html = client.get("/impact").get_data(as_text=True)
    assert "<script>alert(1)</script>" not in home_html


def test_no_default_admin_created_without_env_credentials(tmp_path):
    from cybershield import create_app

    app_no_env = create_app({
        "TESTING": True,
        "DATABASE_PATH": str(tmp_path / "no_admin.db"),
        "SECRET_KEY": "ephemeral-test-key",
        "DEFAULT_ADMIN_EMAIL": "",
        "DEFAULT_ADMIN_PASSWORD": "",
    })
    with app_no_env.app_context():
        admins = get_db().execute("SELECT COUNT(*) AS cnt FROM users WHERE role = 'admin'").fetchone()["cnt"]
        assert admins == 0
