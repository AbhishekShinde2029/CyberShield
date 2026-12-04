"""Tests for Forgot Password, one-time Reset Password tokens, and Admin Learner Reset Helper."""
from __future__ import annotations

from datetime import datetime, timedelta, timezone
from urllib.parse import urlparse

from cybershield.auth import _hash_reset_token
from cybershield.db import get_db
from tests.conftest import get_csrf_from_html, login_admin, register_and_login


def test_forgot_password_non_enumerating_and_no_token_leak(client):
    register_and_login(client, "fp_learner@example.com")
    csrf = get_csrf_from_html(client.get("/forgot-password").get_data(as_text=True))

    res_known = client.post(
        "/forgot-password",
        data={"csrf_token": csrf, "email": "fp_learner@example.com"},
    )
    res_unknown = client.post(
        "/forgot-password",
        data={"csrf_token": csrf, "email": "nobody@example.com"},
    )
    assert res_known.status_code == 200
    assert res_unknown.status_code == 200
    assert res_known.get_data(as_text=True) == res_unknown.get_data(as_text=True)
    assert "/reset-password/" not in res_known.get_data(as_text=True)


def test_admin_generated_reset_link_works_once_and_blocks_admin_target(app, client):
    register_and_login(client, "learner_reset@example.com", password="OldPassword@123")
    csrf_l = get_csrf_from_html(client.get("/").get_data(as_text=True))
    client.post("/logout", data={"csrf_token": csrf_l})

    a_csrf = login_admin(client, app)

    # Admin cannot generate reset link for an admin account via web API
    admin_target = client.post(
        "/api/admin/reset-link",
        headers={"X-CSRF-Token": a_csrf},
        json={"email": app.config["DEFAULT_ADMIN_EMAIL"]},
    )
    assert admin_target.status_code == 403

    # Admin generates 1-time reset link for learner
    gen = client.post(
        "/api/admin/reset-link",
        headers={"X-CSRF-Token": a_csrf},
        json={"email": "learner_reset@example.com"},
    )
    assert gen.status_code == 201
    reset_path = urlparse(gen.get_json()["reset_url"]).path
    raw_token = reset_path.rsplit("/", 1)[-1]

    # Log out admin and open reset page
    client.post("/logout", data={"csrf_token": a_csrf})
    reset_get = client.get(reset_path)
    assert reset_get.status_code == 200
    r_csrf = get_csrf_from_html(reset_get.get_data(as_text=True))

    # Mismatched passwords fail
    bad_match = client.post(
        reset_path,
        data={"csrf_token": r_csrf, "new_password": "NewPassword@2026", "confirm_password": "Different@2026"},
    )
    assert bad_match.status_code == 400

    # Valid password update succeeds
    good_reset = client.post(
        reset_path,
        data={"csrf_token": r_csrf, "new_password": "NewPassword@2026", "confirm_password": "NewPassword@2026"},
    )
    assert good_reset.status_code == 200
    assert "Password Updated!" in good_reset.get_data(as_text=True)

    # Second use of same token fails (single-use)
    assert client.get(reset_path).status_code == 400

    # Token stored hashed, not raw
    with app.app_context():
        row = get_db().execute(
            "SELECT token_hash, used FROM password_reset_tokens WHERE token_hash = ?",
            (_hash_reset_token(raw_token),),
        ).fetchone()
        assert row is not None
        assert row["used"] == 1

    # Old password fails, new password logs in
    l_csrf = get_csrf_from_html(client.get("/auth").get_data(as_text=True))
    assert client.post(
        "/login",
        data={"csrf_token": l_csrf, "email": "learner_reset@example.com", "password": "OldPassword@123"},
    ).status_code == 401
    assert client.post(
        "/login",
        data={"csrf_token": l_csrf, "email": "learner_reset@example.com", "password": "NewPassword@2026"},
    ).status_code == 302


def test_expired_reset_token_rejected_and_smtp_hook_called(app, client, monkeypatch):
    register_and_login(client, "smtp_user@example.com", password="OldPassword@123")
    csrf = get_csrf_from_html(client.get("/").get_data(as_text=True))
    client.post("/logout", data={"csrf_token": csrf})

    sent_calls = []
    monkeypatch.setitem(app.config, "SMTP_HOST", "smtp.example.test")
    monkeypatch.setitem(app.config, "SMTP_FROM", "noreply@example.test")

    def fake_send(to_email, reset_url, cfg):
        sent_calls.append((to_email, reset_url))
        return True

    monkeypatch.setattr("cybershield.routes.send_reset_email", fake_send)

    fp_csrf = get_csrf_from_html(client.get("/forgot-password").get_data(as_text=True))
    resp = client.post(
        "/forgot-password",
        data={"csrf_token": fp_csrf, "email": "smtp_user@example.com"},
    )
    assert resp.status_code == 200
    assert len(sent_calls) == 1
    reset_path = urlparse(sent_calls[0][1]).path
    raw_token = reset_path.rsplit("/", 1)[-1]

    # Force expiry into the past
    with app.app_context():
        db = get_db()
        past = (datetime.now(timezone.utc) - timedelta(minutes=5)).isoformat()
        db.execute(
            "UPDATE password_reset_tokens SET expires_at = ? WHERE token_hash = ?",
            (past, _hash_reset_token(raw_token)),
        )
        db.commit()

    assert client.get(reset_path).status_code == 400
