"""Create or update a CyberShield administrator account safely without hardcoding credentials."""
from __future__ import annotations

import argparse
import getpass
import os
import sys
from pathlib import Path
from werkzeug.security import generate_password_hash

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from cybershield import create_app
from cybershield.db import get_db


def main() -> int:
    parser = argparse.ArgumentParser(description="Create or rotate CyberShield admin credentials.")
    parser.add_argument("--email", default=os.environ.get("CYBERSHIELD_ADMIN_EMAIL", ""), help="Admin email address")
    parser.add_argument("--name", default="Community Coordinator", help="Admin display name")
    args = parser.parse_args()

    email = (args.email or input("Admin email: ")).strip().lower()
    if "@" not in email or len(email) < 5:
        print("Error: valid email address required.", file=sys.stderr)
        return 1

    password = os.environ.get("CYBERSHIELD_ADMIN_PASSWORD") or getpass.getpass("Admin password (min 12 chars recommended): ")
    if len(password) < 8:
        print("Error: password must be at least 8 characters.", file=sys.stderr)
        return 1

    app = create_app()
    with app.app_context():
        db = get_db()
        existing = db.execute("SELECT user_id FROM users WHERE email = ?", (email,)).fetchone()
        if existing is None:
            db.execute(
                """
                INSERT INTO users (name, pseudonym, email, password_hash, role, preferred_language, points)
                VALUES (?, ?, ?, ?, 'admin', 'en', 0)
                """,
                (args.name, f"Coordinator-{os.getpid() % 1000}", email, generate_password_hash(password)),
            )
            action = "Created"
        else:
            db.execute(
                "UPDATE users SET password_hash = ?, role = 'admin', name = ? WHERE user_id = ?",
                (generate_password_hash(password), args.name, existing["user_id"]),
            )
            action = "Updated"
        db.commit()
    print(f"{action} admin account for {email}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
