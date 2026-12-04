"""Tests for Admin analytics, Campaign QR/CSV export, EN/HI/KN i18n, and FAQ assistant."""
from __future__ import annotations

from cybershield.db import get_db
from tests.conftest import get_csrf_from_html, login_admin, register_and_login


def test_admin_analytics_campaigns_qr_and_csv(app, client):
    # Create learner activity (pre 50%, post 100%)
    register_and_login(client, "cohort1@example.com", alias="CohortFox1")
    l_csrf = get_csrf_from_html(client.get("/quiz").get_data(as_text=True))

    pre_q = client.post(
        "/api/quiz/start",
        headers={"X-CSRF-Token": l_csrf},
        json={"quiz_type": "pre_test", "limit": 4},
    ).get_json()
    with app.app_context():
        db = get_db()
        qids = [q["question_id"] for q in pre_q["questions"]]
        rows = db.execute(
            f"SELECT question_id, correct_option FROM questions WHERE question_id IN ({','.join('?' for _ in qids)})",
            qids,
        ).fetchall()
        half_correct = {str(r["question_id"]): r["correct_option"] for r in rows[:2]}
    client.post(
        "/api/quiz/submit",
        headers={"X-CSRF-Token": l_csrf},
        json={"quiz_token": pre_q["quiz_token"], "answers": half_correct},
    )

    post_q = client.post(
        "/api/quiz/start",
        headers={"X-CSRF-Token": l_csrf},
        json={"quiz_type": "post_test", "limit": 4},
    ).get_json()
    with app.app_context():
        db = get_db()
        qids2 = [q["question_id"] for q in post_q["questions"]]
        all_correct = {
            str(r["question_id"]): r["correct_option"]
            for r in db.execute(
                f"SELECT question_id, correct_option FROM questions WHERE question_id IN ({','.join('?' for _ in qids2)})",
                qids2,
            ).fetchall()
        }
    client.post(
        "/api/quiz/submit",
        headers={"X-CSRF-Token": l_csrf},
        json={"quiz_token": post_q["quiz_token"], "answers": all_correct},
    )
    client.post("/logout", data={"csrf_token": l_csrf})

    # Admin checks analytics + creates campaign + downloads QR + records attendance + exports CSV
    a_csrf = login_admin(client, app)
    stats = client.get("/api/admin/analytics").get_json()
    assert stats["total_learners"] == 1
    assert stats["impact"]["pre_avg"] == 50.0
    assert stats["impact"]["post_avg"] == 100.0
    assert stats["impact"]["percentage_point_increase"] == 50.0
    assert stats["impact"]["relative_improvement_pct"] == 100.0

    camp_resp = client.post(
        "/api/admin/campaigns",
        headers={"X-CSRF-Token": a_csrf},
        json={
            "campaign_name": "Rural Youth Cyber Workshop",
            "location": "Panchayat Hall",
            "event_date": "2026-12-10",
            "target_module": "digital-arrest",
            "expected_participants": 45,
        },
    )
    assert camp_resp.status_code == 201
    camp = camp_resp.get_json()

    qr_resp = client.get(f"/admin/campaigns/{camp['campaign_code']}/qr.png")
    assert qr_resp.status_code == 200
    assert qr_resp.mimetype == "image/png"
    assert qr_resp.data[:4] == b"\x89PNG"

    att_resp = client.post(
        f"/api/admin/campaigns/{camp['campaign_id']}/attendance",
        headers={"X-CSRF-Token": a_csrf},
        json={"attendee_label": "VillageYouth-01", "pre_score": 40, "post_score": 90},
    )
    assert att_resp.status_code == 201
    assert att_resp.get_json()["recorded_attendance"] == 1

    csv_resp = client.get(f"/admin/campaigns/{camp['campaign_id']}/export.csv")
    assert csv_resp.status_code == 200
    csv_text = csv_resp.get_data(as_text=True)
    assert "Rural Youth Cyber Workshop" in csv_text
    assert "VillageYouth-01" in csv_text

    # QR entry link sets campaign session and redirects cleanly
    entry = client.get(f"/campaign/{camp['campaign_code']}", follow_redirects=False)
    assert entry.status_code == 302
    assert "/learn#mod-digital-arrest" in entry.headers["Location"]


def test_multilingual_switching_and_faq_assistant(client):
    hi_resp = client.get("/set-language/hi", follow_redirects=True)
    assert "साइबरशील्ड" in hi_resp.get_data(as_text=True)

    kn_resp = client.get("/set-language/kn", follow_redirects=True)
    assert "ಸೈಬರ್‌ಶೀಲ್ಡ್" in kn_resp.get_data(as_text=True)

    client.get("/set-language/en", follow_redirects=True)
    csrf = get_csrf_from_html(client.get("/").get_data(as_text=True))

    faq_apk = client.post(
        "/api/assistant",
        headers={"X-CSRF-Token": csrf},
        json={"question": "What should I do if I installed a suspicious APK?"},
    ).get_json()
    assert faq_apk["matched"] is True
    assert "1930" in faq_apk["answer"]
    assert "cybercrime.gov.in" in faq_apk["answer"]
