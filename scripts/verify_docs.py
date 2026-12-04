"""Verify documentation deliverables, database DDL parity, and Mermaid diagrams."""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main() -> int:
    required_files = [
        ROOT / "README.md",
        ROOT / "docs" / "PROJECT_REPORT.md",
        ROOT / "database" / "schema_sqlite.sql",
        ROOT / "database" / "schema_mysql.sql",
    ]
    for path in required_files:
        assert path.is_file(), f"Missing required file: {path}"

    report = (ROOT / "docs" / "PROJECT_REPORT.md").read_text(encoding="utf-8")
    for section in (
        "Abstract",
        "Problem Statement",
        "Objectives",
        "Literature Survey",
        "Proposed System",
        "Software & Hardware Requirements",
        "System Architecture Diagram",
        "Use-Case Diagram",
        "DFD Level 0",
        "DFD Level 1",
        "ER Diagram",
        "Testing Table",
        "Community Survey",
        "Conclusion",
    ):
        assert section in report, f"Missing report section: {section}"

    assert report.count("```mermaid") >= 4, "Expected at least 4 Mermaid diagrams (Architecture, Use-Case, DFD, ER)"

    mysql_sql = (ROOT / "database" / "schema_mysql.sql").read_text(encoding="utf-8")
    sqlite_sql = (ROOT / "database" / "schema_sqlite.sql").read_text(encoding="utf-8")
    for table in ("users", "modules", "questions", "quiz_attempts", "simulations", "simulation_results", "campaigns", "feedback"):
        assert f"CREATE TABLE IF NOT EXISTS {table}" in mysql_sql, f"Missing MySQL table: {table}"
        assert f"CREATE TABLE IF NOT EXISTS {table}" in sqlite_sql, f"Missing SQLite table: {table}"

    print("DOC CHECK PASS: All required report sections, 4 Mermaid diagrams, and SQLite/MySQL parity verified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
