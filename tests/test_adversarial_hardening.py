"""Adversarial regression tests verifying hardening fixes from security audit."""
from __future__ import annotations

import json
import time
from cybershield.db import get_db
from tests.conftest import get_csrf_from_html, login_admin, register_and_login


def test_open_redirect_protocol_relative_blocked(client):
    resp_lang = client.get("/set-language/hi?next=//evil.example.com/phish", follow_redirects=False)
    assert resp_lang.status_code == 302
    assert resp_lang.headers["Location"] == "/"

    page = client.get("/auth?next=//evil.example.com")
    assert b"//evil.example.com" not in page.data


def test_non_dict_json_and_bad_types_return_400_not_500(app, client):
    register_and_login(client, "adv1@example.com")
    csrf = get_csrf_from_html(client.get("/quiz").get_data(as_text=True))

    for bad_body in ("[]", '"hello"', "123"):
        for endpoint in ("/api/assistant", "/api/app-checker/analyze", "/api/quiz/start", "/api/feedback"):
            r = client.post(
                endpoint,
                headers={"X-CSRF-Token": csrf, "Content-Type": "application/json"},
                data=bad_body,
            )
            assert r.status_code == 400, f"{endpoint} failed on {bad_body}: {r.status_code}"

    # Bool module_id and invalid quiz limit
    assert client.post(
        "/api/modules/complete",
        headers={"X-CSRF-Token": csrf},
        json={"module_id": True, "checklist_completed": True, "mini_quiz_answer": "A"},
    ).status_code == 400

    assert client.post(
        "/api/quiz/start",
        headers={"X-CSRF-Token": csrf},
        json={"quiz_type": "practice", "limit": "not-an-int"},
    ).status_code == 400

    assert client.post(
        "/api/quiz/start",
        headers={"X-CSRF-Token": csrf},
        json={"quiz_type": "practice", "category": "invalid_cat"},
    ).status_code == 400

    assert client.post(
        "/api/app-checker/analyze",
        headers={"X-CSRF-Token": csrf},
        json={"app_name": "Test", "permissions": "read_sms"},
    ).status_code == 400


def test_quiz_token_replay_and_expired_timer_blocked(app, client):
    register_and_login(client, "adv_quiz@example.com")
    csrf = get_csrf_from_html(client.get("/quiz").get_data(as_text=True))

    start = client.post(
        "/api/quiz/start",
        headers={"X-CSRF-Token": csrf},
        json={"quiz_type": "timed", "limit": 6},
    ).get_json()

    # Save session cookie before first submit to simulate cookie replay
    with client.session_transaction() as sess:
        saved_active = dict(sess["active_quiz"])

    first_sub = client.post(
        "/api/quiz/submit",
        headers={"X-CSRF-Token": csrf},
        json={"quiz_token": start["quiz_token"], "answers": {}},
    )
    assert first_sub.status_code == 200

    # Replay restored session cookie with same quiz_token
    with client.session_transaction() as sess:
        sess["active_quiz"] = saved_active

    replay_sub = client.post(
        "/api/quiz/submit",
        headers={"X-CSRF-Token": csrf},
        json={"quiz_token": start["quiz_token"], "answers": {}},
    )
    assert replay_sub.status_code == 400
    assert "already been submitted" in replay_sub.get_json()["error"]

    # Expired timed quiz cannot qualify for certificate or award timed badge
    start2 = client.post(
        "/api/quiz/start",
        headers={"X-CSRF-Token": csrf},
        json={"quiz_type": "timed", "limit": 6},
    ).get_json()
    with client.session_transaction() as sess:
        sess["active_quiz"] = {**sess["active_quiz"], "started_at": time.time() - 9999}

    with app.app_context():
        db = get_db()
        qids = [q["question_id"] for q in start2["questions"]]
        correct_map = {
            str(r["question_id"]): r["correct_option"]
            for r in db.execute(
                f"SELECT question_id, correct_option FROM questions WHERE question_id IN ({','.join('?' for _ in qids)})",
                qids,
            ).fetchall()
        }

    expired_sub = client.post(
        "/api/quiz/submit",
        headers={"X-CSRF-Token": csrf},
        json={"quiz_token": start2["quiz_token"], "answers": correct_map},
    ).get_json()
    assert expired_sub["timed_out"] is True
    assert expired_sub["new_badges"] == []
    assert expired_sub["cert_status"]["best_post_score"] == 0.0


def test_compromised_digital_arrest_does_not_unlock_certificate(app, client):
    register_and_login(client, "adv_cert@example.com")
    csrf = get_csrf_from_html(client.get("/learn").get_data(as_text=True))

    with app.app_context():
        db = get_db()
        mods = db.execute("SELECT module_id, content_json FROM modules ORDER BY display_order").fetchall()
    for mod in mods:
        mini_ans = json.loads(mod["content_json"])["mini_quiz"]["correct"]
        client.post(
            "/api/modules/complete",
            headers={"X-CSRF-Token": csrf},
            json={"module_id": mod["module_id"], "checklist_completed": True, "mini_quiz_answer": mini_ans},
        )

    # Lose money in Digital Arrest sim (score=10, compromised)
    client.post(
        "/api/digital-arrest/step",
        headers={"X-CSRF-Token": csrf},
        json={"node_id": "call_incoming", "choice_id": "stay_obey", "path": []},
    )
    client.post(
        "/api/digital-arrest/step",
        headers={"X-CSRF-Token": csrf},
        json={"node_id": "pressure_escalation", "choice_id": "transfer_money", "path": [{"node": "call_incoming", "choice": "stay_obey"}]},
    )

    # Pass comprehensive post-test 100%
    post = client.post(
        "/api/quiz/start",
        headers={"X-CSRF-Token": csrf},
        json={"quiz_type": "post_test", "limit": 6},
    ).get_json()
    with app.app_context():
        db = get_db()
        qids = [q["question_id"] for q in post["questions"]]
        correct_map = {
            str(r["question_id"]): r["correct_option"]
            for r in db.execute(
                f"SELECT question_id, correct_option FROM questions WHERE question_id IN ({','.join('?' for _ in qids)})",
                qids,
            ).fetchall()
        }
    res = client.post(
        "/api/quiz/submit",
        headers={"X-CSRF-Token": csrf},
        json={"quiz_token": post["quiz_token"], "answers": correct_map},
    ).get_json()
    assert res["cert_status"]["digital_arrest_completed"] is False
    assert res["cert_status"]["eligible"] is False
    assert client.get("/certificate").status_code == 403


def test_point_farming_deduplication_and_csv_formula_neutralization_and_aadhaar_comment(app, client):
    register_and_login(client, "adv_farm@example.com")
    csrf = get_csrf_from_html(client.get("/scam-challenge").get_data(as_text=True))

    # Solve same scam item twice; points awarded once (+10)
    client.post("/api/scam-challenge/evaluate", headers={"X-CSRF-Token": csrf}, json={"id": "scam-1", "choice": "Scam"})
    client.post("/api/scam-challenge/evaluate", headers={"X-CSRF-Token": csrf}, json={"id": "scam-1", "choice": "Scam"})
    with app.app_context():
        pts = get_db().execute("SELECT points FROM users WHERE email = ?", ("adv_farm@example.com",)).fetchone()["points"]
        assert pts == 20  # 10 initial registration + 10 once for scam-1

    # Embedded 12-digit Aadhaar in long feedback comment blocked
    fb_bad = client.post(
        "/api/feedback",
        headers={"X-CSRF-Token": csrf},
        json={"rating": 5, "confidence_after": 5, "comments": "Great workshop! My Aadhaar is 1234 5678 9012 for notes."},
    )
    assert fb_bad.status_code == 400

    client.post("/logout", data={"csrf_token": csrf})
    a_csrf = login_admin(client, app)

    camp = client.post(
        "/api/admin/campaigns",
        headers={"X-CSRF-Token": a_csrf},
        json={"campaign_name": "=CMD|calc", "location": "+Sum(A1)", "event_date": "2026-12-12"},
    ).get_json()

    bad_att = client.post(
        f"/api/admin/campaigns/{camp['campaign_id']}/attendance",
        headers={"X-CSRF-Token": a_csrf},
        json={"attendee_label": "@Attacker", "pre_score": 150},
    )
    assert bad_att.status_code == 400

    client.post(
        f"/api/admin/campaigns/{camp['campaign_id']}/attendance",
        headers={"X-CSRF-Token": a_csrf},
        json={"attendee_label": "=HYPERLINK()", "pre_score": 45, "post_score": 85},
    )
    csv_text = client.get(f"/admin/campaigns/{camp['campaign_id']}/export.csv").get_data(as_text=True)
    assert "'=CMD|calc" in csv_text
    assert "'+Sum(A1)" in csv_text
    assert "'=HYPERLINK()" in csv_text
