"""Tests for randomized/timed quiz scoring, pre/post impact math, certificate gating, and privacy."""
from __future__ import annotations

import json
from cybershield.db import get_db
from cybershield.engine import compute_pre_post_impact
from tests.conftest import get_csrf_from_html, register_and_login


def test_pre_post_impact_formula_math():
    res = compute_pre_post_impact(40.0, 80.0)
    assert res["percentage_point_increase"] == 40.0
    assert res["relative_improvement_pct"] == 100.0

    zero_pre = compute_pre_post_impact(0.0, 75.0)
    assert zero_pre["percentage_point_increase"] == 75.0
    assert zero_pre["relative_improvement_pct"] is None


def test_quiz_scoring_and_certificate_strict_gating(app, client):
    register_and_login(client, "certuser@example.com", name="Meera Kumari", alias="MeeraShield01")
    csrf = get_csrf_from_html(client.get("/quiz").get_data(as_text=True))

    # 1. Certificate must be blocked before completing learning programme
    assert client.get("/certificate").status_code == 403

    # 2. Take Baseline Pre-Test (answer intentionally low)
    start_pre = client.post(
        "/api/quiz/start",
        headers={"X-CSRF-Token": csrf},
        json={"quiz_type": "pre_test", "difficulty": "all", "limit": 6},
    )
    assert start_pre.status_code == 200
    pre_data = start_pre.get_json()
    assert len(pre_data["questions"]) == 6

    pre_submit = client.post(
        "/api/quiz/submit",
        headers={"X-CSRF-Token": csrf},
        json={"quiz_token": pre_data["quiz_token"], "answers": {}},
    )
    assert pre_submit.status_code == 200
    assert pre_submit.get_json()["percentage"] == 0.0

    # 3. Pass Post-Test with 100%, still blocked without 6 modules + digital arrest!
    start_post = client.post(
        "/api/quiz/start",
        headers={"X-CSRF-Token": csrf},
        json={"quiz_type": "post_test", "difficulty": "all", "limit": 6},
    ).get_json()

    with app.app_context():
        db = get_db()
        qids = [q["question_id"] for q in start_post["questions"]]
        correct_map = {
            str(r["question_id"]): r["correct_option"]
            for r in db.execute(
                f"SELECT question_id, correct_option FROM questions WHERE question_id IN ({','.join('?' for _ in qids)})",
                qids,
            ).fetchall()
        }

    post_submit = client.post(
        "/api/quiz/submit",
        headers={"X-CSRF-Token": csrf},
        json={"quiz_token": start_post["quiz_token"], "answers": correct_map},
    ).get_json()
    assert post_submit["percentage"] == 100.0
    assert post_submit["cert_status"]["eligible"] is False
    assert client.get("/certificate").status_code == 403

    # 4. Complete all 6 modules + Digital Arrest simulation
    with app.app_context():
        db = get_db()
        mods = db.execute("SELECT module_id, content_json FROM modules ORDER BY display_order").fetchall()
    for mod in mods:
        mini_ans = json.loads(mod["content_json"])["mini_quiz"]["correct"]
        resp = client.post(
            "/api/modules/complete",
            headers={"X-CSRF-Token": csrf},
            json={"module_id": mod["module_id"], "checklist_completed": True, "mini_quiz_answer": mini_ans},
        )
        assert resp.get_json()["passed"] is True

    # Complete Digital Arrest simulator
    sim_resp = client.post(
        "/api/digital-arrest/step",
        headers={"X-CSRF-Token": csrf},
        json={"node_id": "call_incoming", "choice_id": "hang_up_verify", "path": []},
    )
    assert sim_resp.status_code == 200

    # 5. Certificate now unlocks and prints recipient name + Certificate ID
    cert_resp = client.get("/certificate")
    assert cert_resp.status_code == 200
    cert_html = cert_resp.get_data(as_text=True)
    assert "Meera Kumari" in cert_html
    assert "CS-" in cert_html


def test_timed_quiz_metadata_and_leaderboard_pseudonym_privacy(client):
    register_and_login(client, "hidden_email_pii@example.com", name="Private Real Name", alias="PublicOwl99")
    csrf = get_csrf_from_html(client.get("/quiz").get_data(as_text=True))

    timed = client.post(
        "/api/quiz/start",
        headers={"X-CSRF-Token": csrf},
        json={"quiz_type": "timed", "difficulty": "beginner", "limit": 6},
    ).get_json()
    assert timed["time_limit_seconds"] >= 180

    impact_html = client.get("/impact").get_data(as_text=True)
    assert "PublicOwl99" in impact_html
    assert "hidden_email_pii@example.com" not in impact_html
    assert "Private Real Name" not in impact_html
