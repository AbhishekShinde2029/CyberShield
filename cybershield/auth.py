"""Authentication, password hashing, CSRF protection, and RBAC helpers."""
from __future__ import annotations

import hashlib
import hmac
import re
import secrets
import smtplib
from datetime import date, datetime, timedelta, timezone
from email.message import EmailMessage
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


def _hash_reset_token(raw_token: str) -> str:
    return hashlib.sha256(raw_token.encode("utf-8")).hexdigest()


def create_password_reset_token(db_conn, user_id: int, ttl_minutes: int = 30) -> str:
    """Generate a single-use expiring password reset token (stored hashed in DB)."""
    db_conn.execute(
        "UPDATE password_reset_tokens SET used = 1 WHERE user_id = ? AND used = 0",
        (user_id,),
    )
    raw_token = secrets.token_urlsafe(32)
    expires_at = (datetime.now(timezone.utc) + timedelta(minutes=ttl_minutes)).isoformat()
    db_conn.execute(
        """
        INSERT INTO password_reset_tokens (user_id, token_hash, expires_at, used)
        VALUES (?, ?, ?, 0)
        """,
        (user_id, _hash_reset_token(raw_token), expires_at),
    )
    db_conn.commit()
    return raw_token


def verify_reset_token(db_conn, raw_token: str) -> dict | None:
    """Validate a raw password reset token against stored hash, usage flag, and expiry."""
    if not raw_token or len(raw_token) < 16:
        return None
    row = db_conn.execute(
        """
        SELECT prt.token_id, prt.user_id, prt.expires_at, prt.used, u.email, u.name
        FROM password_reset_tokens prt
        JOIN users u ON u.user_id = prt.user_id
        WHERE prt.token_hash = ? AND prt.used = 0
        """,
        (_hash_reset_token(raw_token),),
    ).fetchone()
    if row is None:
        return None
    try:
        expires_dt = datetime.fromisoformat(str(row["expires_at"]))
        if expires_dt.tzinfo is None:
            expires_dt = expires_dt.replace(tzinfo=timezone.utc)
    except ValueError:
        return None
    if datetime.now(timezone.utc) > expires_dt:
        return None
    return dict(row)


def consume_reset_tokens(db_conn, user_id: int) -> None:
    """Invalidate all reset tokens for user after password change."""
    db_conn.execute("UPDATE password_reset_tokens SET used = 1 WHERE user_id = ?", (user_id,))


def send_reset_email(to_email: str, reset_url: str, app_config: dict) -> bool:
    """Send password reset link via configured SMTP server; returns False if unconfigured."""
    host = app_config.get("SMTP_HOST") or ""
    sender = app_config.get("SMTP_FROM") or app_config.get("SMTP_USER") or ""
    if not host or not sender:
        return False
    msg = EmailMessage()
    msg["Subject"] = "CyberShield Password Reset"
    msg["From"] = sender
    msg["To"] = to_email
    msg.set_content(
        "You requested a password reset for your CyberShield account.\n\n"
        f"Open this one-time link (valid for 30 minutes):\n{reset_url}\n\n"
        "If you did not request this reset, you can safely ignore this message."
    )
    port = int(app_config.get("SMTP_PORT") or 587)
    user = app_config.get("SMTP_USER") or ""
    password = app_config.get("SMTP_PASSWORD") or ""
    use_tls = bool(app_config.get("SMTP_USE_TLS", True))
    with smtplib.SMTP(host, port, timeout=15) as server:
        if use_tls:
            server.starttls()
        if user and password:
            server.login(user, password)
        server.send_message(msg)
    return True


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
