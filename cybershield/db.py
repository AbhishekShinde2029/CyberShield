"""SQLite database initialization, connection handling, and schema seeding."""
from __future__ import annotations

import json
import os
import sqlite3
from pathlib import Path
from flask import current_app, g
from werkzeug.security import generate_password_hash

from cybershield.seed_data import (
    DIGITAL_ARREST_SCENARIO,
    MODULES_SEED,
    QUESTIONS_SEED,
    SCAM_CHALLENGE_SEED,
)


def get_db() -> sqlite3.Connection:
    """Return a per-request SQLite connection with foreign keys enabled."""
    if "db" not in g:
        db_path = Path(current_app.config["DATABASE_PATH"])
        db_path.parent.mkdir(parents=True, exist_ok=True)
        conn = sqlite3.connect(str(db_path), timeout=30.0, detect_types=sqlite3.PARSE_DECLTYPES)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON;")
        g.db = conn
    return g.db


def close_db(_error: BaseException | None = None) -> None:
    """Close the per-request database connection."""
    conn = g.pop("db", None)
    if conn is not None:
        conn.close()


def init_db(app) -> None:
    """Create schema tables and seed educational content idempotently."""
    schema_path = Path(app.config["BASE_DIR"]) / "database" / "schema_sqlite.sql"
    schema_sql = schema_path.read_text(encoding="utf-8")

    db_path = Path(app.config["DATABASE_PATH"])
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(db_path), timeout=30.0)
    conn.row_factory = sqlite3.Row
    try:
        conn.execute("PRAGMA journal_mode = WAL;")
        conn.execute("PRAGMA foreign_keys = ON;")
        conn.executescript(schema_sql)
        cols = {row["name"] for row in conn.execute("PRAGMA table_info(quiz_attempts)").fetchall()}
        if "qualifies_for_cert" not in cols:
            conn.execute("ALTER TABLE quiz_attempts ADD COLUMN qualifies_for_cert INTEGER NOT NULL DEFAULT 0")
        _seed_educational_data(conn, app)
        conn.commit()
    finally:
        conn.close()


def _seed_educational_data(conn: sqlite3.Connection, app) -> None:
    """Seed learning modules, questions, simulations, and default admin if missing."""
    existing_modules = conn.execute("SELECT COUNT(*) AS cnt FROM modules").fetchone()["cnt"]
    if existing_modules == 0:
        for mod in MODULES_SEED:
            conn.execute(
                """
                INSERT INTO modules (
                    slug, category, display_order,
                    title_en, title_hi, title_kn,
                    summary_en, summary_hi, summary_kn,
                    content_json
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    mod["slug"],
                    mod["category"],
                    mod["display_order"],
                    mod["title"]["en"],
                    mod["title"]["hi"],
                    mod["title"]["kn"],
                    mod["summary"]["en"],
                    mod["summary"]["hi"],
                    mod["summary"]["kn"],
                    json.dumps(mod["content"], ensure_ascii=False),
                ),
            )

    module_map = {
        row["slug"]: row["module_id"]
        for row in conn.execute("SELECT module_id, slug FROM modules").fetchall()
    }

    existing_questions = conn.execute("SELECT COUNT(*) AS cnt FROM questions").fetchone()["cnt"]
    if existing_questions == 0:
        for q in QUESTIONS_SEED:
            module_id = module_map[q["module_slug"]]
            conn.execute(
                """
                INSERT INTO questions (
                    module_id, category, difficulty,
                    question_en, question_hi, question_kn,
                    options_json, correct_option,
                    explanation_en, explanation_hi, explanation_kn
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    module_id,
                    q["category"],
                    q["difficulty"],
                    q["question"]["en"],
                    q["question"]["hi"],
                    q["question"]["kn"],
                    json.dumps(q["options"], ensure_ascii=False),
                    q["correct_option"],
                    q["explanation"]["en"],
                    q["explanation"]["hi"],
                    q["explanation"]["kn"],
                ),
            )

    existing_sims = conn.execute("SELECT COUNT(*) AS cnt FROM simulations").fetchone()["cnt"]
    if existing_sims == 0:
        conn.execute(
            """
            INSERT INTO simulations (slug, title, threat_category, scenario_json)
            VALUES (?, ?, ?, ?)
            """,
            (
                "digital-arrest-call",
                "Digital Arrest Impersonation Simulator",
                "digital_arrest",
                json.dumps(DIGITAL_ARREST_SCENARIO, ensure_ascii=False),
            ),
        )
        conn.execute(
            """
            INSERT INTO simulations (slug, title, threat_category, scenario_json)
            VALUES (?, ?, ?, ?)
            """,
            (
                "scam-detection-challenge",
                "Scam Detection Challenge (SMS, Email, WhatsApp & UPI)",
                "phishing",
                json.dumps(SCAM_CHALLENGE_SEED, ensure_ascii=False),
            ),
        )

    admin_email = (app.config.get("DEFAULT_ADMIN_EMAIL") or "").strip().lower()
    admin_password = app.config.get("DEFAULT_ADMIN_PASSWORD") or ""
    if admin_email and admin_password:
        if len(admin_password) < 8:
            raise ValueError("CYBERSHIELD_ADMIN_PASSWORD must be at least 8 characters.")
        existing_admin = conn.execute(
            "SELECT user_id FROM users WHERE email = ?", (admin_email,)
        ).fetchone()
        if existing_admin is None:
            conn.execute(
                """
                INSERT INTO users (name, pseudonym, email, password_hash, role, preferred_language, points)
                VALUES (?, ?, ?, ?, 'admin', 'en', 0)
                """,
                (
                    "Community Coordinator",
                    "Coordinator-01",
                    admin_email,
                    generate_password_hash(admin_password),
                ),
            )
        elif os.environ.get("CYBERSHIELD_UPDATE_ADMIN_PASSWORD") == "1":
            conn.execute(
                "UPDATE users SET password_hash = ?, role = 'admin' WHERE user_id = ?",
                (generate_password_hash(admin_password), existing_admin["user_id"]),
            )
