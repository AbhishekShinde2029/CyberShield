"""Authentication, password hashing, CSRF protection, and RBAC helpers."""
from __future__ import annotations

import hmac
import re
import secrets
from datetime import date
from functools import wraps
from typing import Callable

from flask import abort, current_app, g, jsonify, redirect, request, session, url_for
from werkzeug.security import check_password_hash, generate_password_hash

from cybershield.db import get_db

PSEUDONYM_ADJECTIVES = (
    "Shield", "Cyber", "Alert", "Safe", "Bright", "Calm", "Smart", "Vigilant", "True", "Wise"
)
PSEUDONYM_NOUNS = (
    "Fox", "Owl", "Falcon", "Beacon", "Guardian", "Lotus", "Compass", "Sparrow", "Tiger", "Cedar"
)


def generate_pseudonym(db_conn) -> str:
    """Create a unique non-PII pseudonym for classroom leaderboards."""
    for _ in range(25):
        adj = secrets.choice(PSEUDONYM_ADJECTIVES)
        noun = secrets.choice(PSEUDONYM_NOUNS)
        suffix = secrets.randbelow(9000) + 1000
        candidate = f"{adj}{noun}-{suffix}"
        exists = db_conn.execute(
            "SELECT 1 FROM users WHERE pseudonym = ?", (candidate,)
        ).fetchone()
        if exists is None:
            return candidate
    return f"Guardian-{secrets.token_hex(3).upper()}"


def sanitize_pseudonym(raw: str | None, db_conn) -> str:
    """Validate an optional user-chosen alias or fall back to an auto-generated pseudonym."""
    if raw:
        cleaned = re.sub(r"[^A-Za-z0-9_-]", "", raw.strip())[:24]
        if len(cleaned) >= 3 and "@" not in raw:
            exists = db_conn.execute(
                "SELECT 1 FROM users WHERE pseudonym = ?", (cleaned,)
            ).fetchone()
            if exists is None:
                return cleaned
    return generate_pseudonym(db_conn)


def get_csrf_token() -> str:
    """Return or initialize the per-session CSRF token."""
    token = session.get("csrf_token")
    if not token:
        token = secrets.token_urlsafe(32)
        session["csrf_token"] = token
    return token


def validate_csrf() -> bool:
    """Verify submitted CSRF token via form body, JSON payload, or header."""
    expected = session.get("csrf_token")
    if not expected:
        return False
    submitted = request.headers.get("X-CSRF-Token") or request.form.get("csrf_token")
    if not submitted and request.is_json:
        payload = request.get_json(silent=True) or {}
        if isinstance(payload, dict):
            submitted = payload.get("csrf_token")
    if not isinstance(submitted, str) or not submitted:
        return False
    return hmac.compare_digest(expected, submitted)


def require_csrf(fn: Callable) -> Callable:
    """Decorator enforcing CSRF verification on state-changing routes."""
    @wraps(fn)
    def wrapper(*args, **kwargs):
        if not validate_csrf():
            if request.is_json or request.path.startswith("/api/"):
                return jsonify({"error": "Invalid or missing CSRF token."}), 403
            abort(403, description="Invalid or missing CSRF token.")
        return fn(*args, **kwargs)
    return wrapper


def load_current_user() -> None:
    """Populate flask.g.user from the authenticated session."""
    user_id = session.get("user_id")
    g.user = None
    if user_id is None:
        return
    db = get_db()
    row = db.execute(
        """
        SELECT user_id, name, pseudonym, email, role, preferred_language,
               points, streak_days, last_active_date, created_at
        FROM users WHERE user_id = ?
        """,
        (user_id,),
    ).fetchone()
    if row is None:
        session.pop("user_id", None)
        return
    g.user = dict(row)


def update_user_streak(db_conn, user_id: int) -> None:
    """Update daily learning streak safely."""
    today_iso = date.today().isoformat()
    row = db_conn.execute(
        "SELECT last_active_date, streak_days FROM users WHERE user_id = ?", (user_id,)
    ).fetchone()
    if row is None:
        return
    last_date = row["last_active_date"]
    streak = int(row["streak_days"] or 1)
    if last_date == today_iso:
        return
    if last_date:
        try:
            delta = (date.fromisoformat(today_iso) - date.fromisoformat(last_date)).days
            streak = streak + 1 if delta == 1 else 1
        except ValueError:
            streak = 1
    else:
        streak = 1
    db_conn.execute(
        "UPDATE users SET streak_days = ?, last_active_date = ? WHERE user_id = ?",
        (streak, today_iso, user_id),
    )


def login_required(fn: Callable) -> Callable:
    """Require an authenticated user for HTML or API routes."""
    @wraps(fn)
    def wrapper(*args, **kwargs):
        if g.get("user") is None:
            if request.is_json or request.path.startswith("/api/"):
                return jsonify({"error": "Authentication required."}), 401
            return redirect(url_for("main.auth_page", next=request.path))
        return fn(*args, **kwargs)
    return wrapper


def admin_required(fn: Callable) -> Callable:
    """Restrict route exclusively to users with role='admin'."""
    @wraps(fn)
    def wrapper(*args, **kwargs):
        user = g.get("user")
        if user is None:
            if request.is_json or request.path.startswith("/api/"):
                return jsonify({"error": "Authentication required."}), 401
            return redirect(url_for("main.auth_page", next=request.path))
        if user.get("role") != "admin":
            if request.is_json or request.path.startswith("/api/"):
                return jsonify({"error": "Admin privileges required."}), 403
            abort(403, description="Admin access required.")
        return fn(*args, **kwargs)
    return wrapper


def hash_password(raw_password: str) -> str:
    """Hash password with Werkzeug strong salted hash."""
    return generate_password_hash(raw_password)


def verify_password(stored_hash: str, candidate: str) -> bool:
    """Verify password against stored hash."""
    return check_password_hash(stored_hash, candidate)


def rotate_session_security_state() -> None:
    """Rotate CSRF token and clear transient quiz state across auth transitions."""
    session["csrf_token"] = secrets.token_urlsafe(32)
    session.pop("active_quiz", None)


def looks_like_sensitive_credential(text: str) -> bool:
    """Detect accidental entry of real-looking Aadhaar/card/OTP strings in demo inputs."""
    if not text:
        return False
    digits_only = re.sub(r"\D", "", text)
    if len(digits_only) in (12, 16) and len(text.strip()) <= 24:
        return True
    # Also scan longer strings (e.g., feedback comments) for 12-digit Aadhaar or 16-digit card numbers
    if re.search(r"(?<!\d)(?:\d[ -]?){12}(?!\d)|(?<!\d)(?:\d[ -]?){16}(?!\d)", text):
        return True
    return False
