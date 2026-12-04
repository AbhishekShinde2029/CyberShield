"""Tests for 6 learning modules, Scam Detection Challenge, Digital Arrest Sim, and App Checker."""
from __future__ import annotations

from cybershield.db import get_db
from cybershield.seed_data import APP_CHECKER_PRESETS
from tests.conftest import get_csrf_from_html, register_and_login


def test_learning_modules_require_checklist_and_quiz_to_complete(app, client):
    register_and_login(client, "learner_mod@example.com")
    csrf = get_csrf_from_html(client.get("/learn").get_data(as_text=True))

    with app.app_context():
        db = get_db()
        modules = db.execute("SELECT module_id, slug FROM modules ORDER BY display_order").fetchall()
        assert len(modules) == 6
        first_id = modules[0]["module_id"]

    # Missing checklist -> 400
    bad_chk = client.post(
        "/api/modules/complete",
        headers={"X-CSRF-Token": csrf},
        json={"module_id": first_id, "checklist_completed": False, "mini_quiz_answer": "B"},
    )
    assert bad_chk.status_code == 400

    # Wrong mini quiz answer -> passed False
    wrong_ans = client.post(
        "/api/modules/complete",
        headers={"X-CSRF-Token": csrf},
        json={"module_id": first_id, "checklist_completed": True, "mini_quiz_answer": "A"},
    )
    assert wrong_ans.status_code == 200
    assert wrong_ans.get_json()["passed"] is False

    # Correct completion -> passed True
    good_ans = client.post(
        "/api/modules/complete",
        headers={"X-CSRF-Token": csrf},
        json={"module_id": first_id, "checklist_completed": True, "mini_quiz_answer": "B"},
    )
    assert good_ans.status_code == 200
    assert good_ans.get_json()["passed"] is True


def test_scam_detection_challenge_evaluation(client):
    csrf = get_csrf_from_html(client.get("/scam-challenge").get_data(as_text=True))

    res_scam = client.post(
        "/api/scam-challenge/evaluate",
        headers={"X-CSRF-Token": csrf},
        json={"id": "scam-1", "choice": "Scam"},
    )
    assert res_scam.status_code == 200
    data1 = res_scam.get_json()
    assert data1["is_correct"] is True
    assert len(data1["red_flags"]) >= 3

    res_wrong = client.post(
        "/api/scam-challenge/evaluate",
        headers={"X-CSRF-Token": csrf},
        json={"id": "scam-2", "choice": "Safe"},
    )
    assert res_wrong.status_code == 200
    assert res_wrong.get_json()["is_correct"] is False


def test_digital_arrest_branching_outcomes(client):
    csrf = get_csrf_from_html(client.get("/digital-arrest").get_data(as_text=True))

    # Branch 1: Optimal immediate hang up
    r1 = client.post(
        "/api/digital-arrest/step",
        headers={"X-CSRF-Token": csrf},
        json={"node_id": "call_incoming", "choice_id": "hang_up_verify", "path": []},
    )
    d1 = r1.get_json()
    assert d1["node"]["terminal"] is True
    assert d1["node"]["score"] == 100
    assert d1["node"]["status"] == "safe_mastery"

    # Branch 2: Stay on call -> escalate -> transfer money (compromised)
    r2 = client.post(
        "/api/digital-arrest/step",
        headers={"X-CSRF-Token": csrf},
        json={"node_id": "call_incoming", "choice_id": "stay_obey", "path": []},
    )
    d2 = r2.get_json()
    assert d2["node_id"] == "pressure_escalation"
    assert d2["node"].get("terminal") is None

    r3 = client.post(
        "/api/digital-arrest/step",
        headers={"X-CSRF-Token": csrf},
        json={"node_id": "pressure_escalation", "choice_id": "transfer_money", "path": d2["path"]},
    )
    d3 = r3.get_json()
    assert d3["node"]["terminal"] is True
    assert d3["node"]["score"] == 10
    assert d3["node"]["status"] == "compromised"


def test_malicious_app_checker_rules_and_disclaimer(client):
    csrf = get_csrf_from_html(client.get("/app-checker").get_data(as_text=True))

    # Preset 1: Flashlight requesting SMS, Contacts, Call Log via WhatsApp APK -> High Risk + Mismatch
    torch = APP_CHECKER_PRESETS[0]
    resp = client.post("/api/app-checker/analyze", headers={"X-CSRF-Token": csrf}, json=torch)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data["risk_level"] == "high"
    assert data["risk_score"] >= 55
    assert "read_sms" in data["mismatched_permissions"]
    assert any(f["rule"] == "Category-Permission Mismatch" for f in data["findings"])
    assert "cannot prove or guarantee" in data["disclaimer"]

    # Preset 4: Official Bank App -> Low Risk
    official = APP_CHECKER_PRESETS[3]
    resp_ok = client.post("/api/app-checker/analyze", headers={"X-CSRF-Token": csrf}, json=official)
    assert resp_ok.status_code == 200
    assert resp_ok.get_json()["risk_level"] == "low"
