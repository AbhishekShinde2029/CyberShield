"""Configuration management for CyberShield."""
from __future__ import annotations

import os
import secrets
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent


def _load_or_create_secret(instance_dir: Path) -> str:
    env_key = os.environ.get("CYBERSHIELD_SECRET_KEY")
    if env_key:
        return env_key
    instance_dir.mkdir(parents=True, exist_ok=True)
    key_file = instance_dir / "secret.key"
    if key_file.is_file():
        stored = key_file.read_text(encoding="utf-8").strip()
        if len(stored) >= 32:
            return stored
    generated = secrets.token_urlsafe(48)
    key_file.write_text(generated, encoding="utf-8")
    return generated


class Config:
    """Default application configuration."""

    BASE_DIR = BASE_DIR
    INSTANCE_DIR = Path(os.environ.get("CYBERSHIELD_INSTANCE_DIR", str(BASE_DIR / "instance")))
    DATABASE_PATH = os.environ.get("CYBERSHIELD_DATABASE_PATH", str(INSTANCE_DIR / "cybershield.db"))
    DB_BACKEND = os.environ.get("CYBERSHIELD_DB_BACKEND", "sqlite")
    MYSQL_DSN = os.environ.get("CYBERSHIELD_MYSQL_DSN", "")

    SECRET_KEY = _load_or_create_secret(INSTANCE_DIR)
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    SESSION_COOKIE_SECURE = os.environ.get("CYBERSHIELD_HTTPS", "0") == "1"
    TRUST_PROXY = os.environ.get("CYBERSHIELD_TRUST_PROXY", "0") == "1"

    SUPPORTED_LANGUAGES = ("en", "hi", "kn")
    DEFAULT_LANGUAGE = "en"

    # Certificate eligibility thresholds (requires programme completion, not mere visit)
    CERT_MIN_MODULES = 6
    CERT_MIN_POST_SCORE = 70.0
    CERT_REQUIRE_DIGITAL_ARREST = True

    # Production/evaluator admin credentials must be supplied via environment variables
    DEFAULT_ADMIN_EMAIL = os.environ.get("CYBERSHIELD_ADMIN_EMAIL", "").strip().lower()
    DEFAULT_ADMIN_PASSWORD = os.environ.get("CYBERSHIELD_ADMIN_PASSWORD", "")

    # Optional SMTP email configuration for self-service password reset links
    SMTP_HOST = os.environ.get("CYBERSHIELD_SMTP_HOST", "").strip()
    SMTP_PORT = int(os.environ.get("CYBERSHIELD_SMTP_PORT", "587") or 587)
    SMTP_USER = os.environ.get("CYBERSHIELD_SMTP_USER", "").strip()
    SMTP_PASSWORD = os.environ.get("CYBERSHIELD_SMTP_PASSWORD", "")
    SMTP_FROM = os.environ.get("CYBERSHIELD_SMTP_FROM", "").strip()
    SMTP_USE_TLS = os.environ.get("CYBERSHIELD_SMTP_USE_TLS", "1") == "1"
