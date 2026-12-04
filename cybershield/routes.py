"""Flask routes, API endpoints, QR code generation, and analytics reporting."""
from __future__ import annotations

import csv
import io
import json
import math
import secrets
import time
from typing import Any
from urllib.parse import urlparse

import qrcode
from flask import (
    Blueprint,
    Response,
    abort,
    current_app,
    g,
    jsonify,
    redirect,
    render_template,
    request,
    send_file,
    session,
    url_for,
)

from cybershield.auth import (
    admin_required,
    consume_reset_tokens,
    create_password_reset_token,
    get_csrf_token,
    hash_password,
    login_required,
    looks_like_sensitive_credential,
    require_csrf,
    rotate_session_security_state,
    sanitize_pseudonym,
    send_reset_email,
    validate_csrf,
    verify_password,
    verify_reset_token,
)
from cybershield.db import get_db
from cybershield.engine import (
    analyze_app_safety,
    answer_safety_faq,
    award_gamification,
    compute_pre_post_impact,
    evaluate_certificate_eligibility,
    grade_quiz_submission,
    prepare_quiz_questions,
)
from cybershield.i18n import get_translations
from cybershield.seed_data import APP_CHECKER_PRESETS, DIGITAL_ARREST_SCENARIO, SCAM_CHALLENGE_SEED

bp = Blueprint("main", __name__)

VALID_DIFFICULTIES = frozenset({"all", "beginner", "intermediate", "advanced"})
VALID_CATEGORIES = frozenset({
    "all", "phishing", "digital_arrest", "malicious_apps", "upi_otp", "social_identity", "passwords"
})


def _safe_redirect_path(candidate: str | None, fallback: str = "/") -> str:
    """Allow only single-leading-slash relative paths without scheme/netloc or backslash."""
    if not candidate or not isinstance(candidate, str):
        return fallback
    stripped = candidate.strip()
    if not stripped.startswith("/") or stripped.startswith("//") or "\\" in stripped:
        return fallback
    parsed = urlparse(stripped)
    if parsed.scheme or parsed.netloc:
        return fallback
    return stripped


def _json_dict() -> dict[str, Any] | None:
    """Parse JSON request body strictly as a dict; return None on non-object JSON."""
    if request.data:
        parsed = request.get_json(silent=True)
        if parsed is None:
            return None
        if not isinstance(parsed, dict):
            return None
        return parsed
    return {}


def _csv_safe(value: Any) -> str:
    """Neutralize spreadsheet formula prefixes (=, +, -, @, tab, CR)."""
    if value is None:
        return ""
    text = str(value)
    if text and text[0] in ("=", "+", "-", "@", "\t", "\r"):
        return "'" + text
    return text


def _current_lang() -> str:
    lang = session.get("lang")
    if lang in ("en", "hi", "kn"):
        return lang
    if g.get("user") and g.user.get("preferred_language") in ("en", "hi", "kn"):
        return g.user["preferred_language"]
    return "en"


@bp.app_context_processor
def inject_template_context() -> dict[str, Any]:
    lang = _current_lang()
    return {
        "lang": lang,
        "t": get_translations(lang),
        "csrf_token": get_csrf_token(),
        "current_user": g.get("user"),
        "active_campaign_code": session.get("campaign_code"),
    }


@bp.route("/healthz")
def healthz():
    return jsonify({"status": "ok"}), 200


@bp.route("/set-language/<lang_code>")
def set_language(lang_code: str):
    if lang_code in ("en", "hi", "kn"):
        session["lang"] = lang_code
        if g.get("user"):
            db = get_db()
            db.execute(
                "UPDATE users SET preferred_language = ? WHERE user_id = ?",
                (lang_code, g.user["user_id"]),
            )
            db.commit()
    candidate = request.args.get("next")
    if not candidate and request.referrer:
        ref_parsed = urlparse(request.referrer)
        candidate = ref_parsed.path + (f"?{ref_parsed.query}" if ref_parsed.query else "")
    return redirect(_safe_redirect_path(candidate, url_for("main.index")))


@bp.route("/")
def index():
    db = get_db()
    stats = _aggregate_community_analytics(db)
    return render_template("index.html", stats=stats)


@bp.route("/auth", methods=["GET"])
def auth_page():
    if g.get("user") is not None:
        return redirect(url_for("main.index"))
    next_url = _safe_redirect_path(request.args.get("next"), "/")
    return render_template("auth.html", next_url=next_url, error=None)


@bp.route("/register", methods=["POST"])
@require_csrf
def register():
    db = get_db()
    name = (request.form.get("name") or "").strip()
    email = (request.form.get("email") or "").strip().lower()
    password = request.form.get("password") or ""
    alias = (request.form.get("pseudonym") or "").strip()
    preferred_lang = request.form.get("preferred_language", "en")
    if preferred_lang not in ("en", "hi", "kn"):
        preferred_lang = "en"

    if len(name) < 2 or "@" not in email or len(password) < 8:
        return render_template(
            "auth.html",
            next_url="/",
            error="Please provide your name, a valid email, and a password of at least 8 characters.",
        ), 400

    if looks_like_sensitive_credential(name) or looks_like_sensitive_credential(alias):
        return render_template(
            "auth.html",
            next_url="/",
            error="For your privacy, never enter Aadhaar, phone/card numbers, or real credentials.",
        ), 400

    existing = db.execute("SELECT 1 FROM users WHERE email = ?", (email,)).fetchone()
    if existing is not None:
        return render_template(
            "auth.html",
            next_url="/",
            error="An account with that email already exists. Please sign in.",
        ), 409

    pseudonym = sanitize_pseudonym(alias, db)
    # Security invariant: registration ALWAYS creates role='learner', never trusting client role fields
    cur = db.execute(
        """
        INSERT INTO users (name, pseudonym, email, password_hash, role, preferred_language, points)
        VALUES (?, ?, ?, ?, 'learner', ?, 10)
        """,
        (name, pseudonym, email, hash_password(password), preferred_lang),
    )
    user_id = cur.lastrowid
    db.execute(
        "INSERT INTO user_badges (user_id, badge_code, badge_name) VALUES (?, 'first_step', 'CyberShield Explorer')",
        (user_id,),
    )
    db.commit()

    session["user_id"] = user_id
    session["lang"] = preferred_lang
    rotate_session_security_state()
    next_url = _safe_redirect_path(request.form.get("next"), "/")
    return redirect(next_url)


@bp.route("/login", methods=["POST"])
@require_csrf
def login():
    db = get_db()
    email = (request.form.get("email") or "").strip().lower()
    password = request.form.get("password") or ""
    next_url = _safe_redirect_path(request.form.get("next"), "/")

    user = db.execute("SELECT * FROM users WHERE email = ?", (email,)).fetchone()
    if user is None or not verify_password(user["password_hash"], password):
        return render_template(
            "auth.html",
            next_url=next_url,
            error="Invalid email or password.",
        ), 401

    session["user_id"] = user["user_id"]
    session["lang"] = user["preferred_language"]
    rotate_session_security_state()
    return redirect(next_url)


@bp.route("/logout", methods=["POST"])
@require_csrf
def logout():
    session.pop("user_id", None)
    rotate_session_security_state()
    return redirect(url_for("main.index"))


def _smtp_is_configured() -> bool:
    return bool(
        current_app.config.get("SMTP_HOST")
        and (current_app.config.get("SMTP_FROM") or current_app.config.get("SMTP_USER"))
    )


@bp.route("/forgot-password", methods=["GET", "POST"])
def forgot_password_page():
    smtp_ready = _smtp_is_configured()
    if request.method == "GET":
        return render_template("forgot_password.html", smtp_ready=smtp_ready, message=None, error=None)

    if not validate_csrf():
        abort(403, description="Invalid or missing CSRF token.")

    email = (request.form.get("email") or "").strip().lower()
    if "@" not in email or len(email) < 5:
        return render_template(
            "forgot_password.html",
            smtp_ready=smtp_ready,
            message=None,
            error="Please enter a valid email address.",
        ), 400

    db = get_db()
    user = db.execute("SELECT user_id, email FROM users WHERE email = ?", (email,)).fetchone()
    if user is not None and smtp_ready:
        raw_token = create_password_reset_token(db, user["user_id"], ttl_minutes=30)
        reset_url = url_for("main.reset_password_page", token=raw_token, _external=True)
        try:
            send_reset_email(user["email"], reset_url, current_app.config)
        except Exception:
            # Avoid enumerating accounts or leaking SMTP internals on failure
            pass

    return render_template(
        "forgot_password.html",
        smtp_ready=smtp_ready,
        message=(
            "If an account exists for that email and email delivery is configured, "
            "a 30-minute reset link has been sent. Otherwise, ask your Community Coordinator (Admin) "
            "to issue a one-time reset link from the Admin panel."
        ),
        error=None,
    )


@bp.route("/reset-password/<token>", methods=["GET", "POST"])
def reset_password_page(token: str):
    db = get_db()
    token_row = verify_reset_token(db, token)
    if request.method == "GET":
        if token_row is None:
            return render_template(
                "reset_password.html",
                token=token,
                valid_token=False,
                success=False,
                error="This password reset link is invalid or has expired. Please request a new one.",
            ), 400
        return render_template(
            "reset_password.html",
            token=token,
            valid_token=True,
            success=False,
            error=None,
        )

    if not validate_csrf():
        abort(403, description="Invalid or missing CSRF token.")

    if token_row is None:
        return render_template(
            "reset_password.html",
            token=token,
            valid_token=False,
            success=False,
            error="This password reset link is invalid, expired, or has already been used.",
        ), 400

    new_password = request.form.get("new_password") or ""
    confirm_password = request.form.get("confirm_password") or ""
    if len(new_password) < 8:
        return render_template(
            "reset_password.html",
            token=token,
            valid_token=True,
            success=False,
            error="New password must be at least 8 characters long.",
        ), 400
    if new_password != confirm_password:
        return render_template(
            "reset_password.html",
            token=token,
            valid_token=True,
            success=False,
            error="Passwords do not match.",
        ), 400

    db.execute(
        "UPDATE users SET password_hash = ? WHERE user_id = ?",
        (hash_password(new_password), token_row["user_id"]),
    )
    consume_reset_tokens(db, token_row["user_id"])
    db.commit()
    rotate_session_security_state()

    return render_template(
        "reset_password.html",
        token=token,
        valid_token=False,
        success=True,
        error=None,
    )


# ---------------------------------------------------------------------------
# 01. Interactive Cyber Awareness Learning Modules
# ---------------------------------------------------------------------------

@bp.route("/learn")
def learn_page():
    db = get_db()
    lang = _current_lang()
    rows = db.execute(
        "SELECT * FROM modules ORDER BY display_order ASC"
    ).fetchall()
    progress_map: dict[int, dict[str, Any]] = {}
    if g.get("user"):
        prog_rows = db.execute(
            "SELECT module_id, checklist_completed, mini_quiz_passed FROM module_progress WHERE user_id = ?",
            (g.user["user_id"],),
        ).fetchall()
        progress_map = {r["module_id"]: dict(r) for r in prog_rows}

    modules_list = []
    for r in rows:
        content = json.loads(r["content_json"])
        prog = progress_map.get(r["module_id"], {"checklist_completed": 0, "mini_quiz_passed": 0})
        modules_list.append({
            "module_id": r["module_id"],
            "slug": r["slug"],
            "category": r["category"],
            "title": r[f"title_{lang}"] or r["title_en"],
            "summary": r[f"summary_{lang}"] or r["summary_en"],
            "explanation": content["explanation"].get(lang) or content["explanation"]["en"],
            "example": content["example"],
            "checklist": content["checklist"].get(lang) or content["checklist"]["en"],
            "takeaway": content["takeaway"].get(lang) or content["takeaway"]["en"],
            "mini_quiz": content["mini_quiz"],
            "icon": content.get("icon", "phishing"),
            "completed": bool(prog["checklist_completed"] and prog["mini_quiz_passed"]),
        })

    completed_count = sum(1 for m in modules_list if m["completed"])
    return render_template("learn.html", modules=modules_list, completed_count=completed_count)


@bp.route("/api/modules/complete", methods=["POST"])
@login_required
@require_csrf
def complete_module():
    db = get_db()
    payload = _json_dict()
    if payload is None:
        return jsonify({"error": "JSON payload must be an object."}), 400
    module_id = payload.get("module_id")
    answer = str(payload.get("mini_quiz_answer") or "").strip().upper()
    checklist_done = bool(payload.get("checklist_completed"))

    if not isinstance(module_id, int) or isinstance(module_id, bool):
        return jsonify({"error": "Invalid module_id"}), 400

    mod = db.execute("SELECT * FROM modules WHERE module_id = ?", (module_id,)).fetchone()
    if mod is None:
        return jsonify({"error": "Module not found"}), 404

    content = json.loads(mod["content_json"])
    mini = content["mini_quiz"]
    is_correct = answer == mini["correct"]

    if not checklist_done:
        return jsonify({
            "passed": False,
            "mini_quiz_correct": is_correct,
            "explanation": mini["explanation"],
            "message": "Please check off all safety checklist items for this module first.",
        }), 400

    if not is_correct:
        return jsonify({
            "passed": False,
            "mini_quiz_correct": False,
            "explanation": mini["explanation"],
            "message": "Review the explanation and try the module mini-quiz again.",
        }), 200

    user_id = g.user["user_id"]
    existing = db.execute(
        "SELECT progress_id FROM module_progress WHERE user_id = ? AND module_id = ?",
        (user_id, module_id),
    ).fetchone()
    new_badges: list[str] = []
    if existing is None:
        db.execute(
            """
            INSERT INTO module_progress (user_id, module_id, checklist_completed, mini_quiz_passed)
            VALUES (?, ?, 1, 1)
            """,
            (user_id, module_id),
        )
        new_badges = award_gamification(db, user_id, 20)
    else:
        db.execute(
            """
            UPDATE module_progress
            SET checklist_completed = 1, mini_quiz_passed = 1, completed_at = CURRENT_TIMESTAMP
            WHERE user_id = ? AND module_id = ?
            """,
            (user_id, module_id),
        )
        new_badges = award_gamification(db, user_id, 0)
    db.commit()

    return jsonify({
        "passed": True,
        "mini_quiz_correct": True,
        "explanation": mini["explanation"],
        "new_badges": new_badges,
        "message": "Module completed! Progress saved.",
    })


# ---------------------------------------------------------------------------
# 02. Scam Detection Challenge
# ---------------------------------------------------------------------------

@bp.route("/scam-challenge")
def scam_challenge_page():
    safe_cards = [
        {
            "id": item["id"],
            "channel": item["channel"],
            "sender": item["sender"],
            "category": item["category"],
            "message": item["message"],
        }
        for item in SCAM_CHALLENGE_SEED
    ]
    return render_template("scam_challenge.html", cards=safe_cards)


@bp.route("/api/scam-challenge/evaluate", methods=["POST"])
@require_csrf
def evaluate_scam_challenge():
    payload = _json_dict()
    if payload is None:
        return jsonify({"error": "JSON payload must be an object."}), 400
    item_id = payload.get("id")
    choice = str(payload.get("choice") or "").strip()
    if choice not in ("Safe", "Suspicious", "Scam"):
        return jsonify({"error": "Choice must be Safe, Suspicious, or Scam."}), 400

    item = next((c for c in SCAM_CHALLENGE_SEED if c["id"] == item_id), None)
    if item is None:
        return jsonify({"error": "Challenge item not found."}), 404

    is_correct = choice in item["accepted_labels"]
    db = get_db()
    new_badges: list[str] = []
    sim = db.execute("SELECT simulation_id FROM simulations WHERE slug = 'scam-detection-challenge'").fetchone()
    if g.get("user") and sim is not None:
        uid = g.user["user_id"]
        already_solved = db.execute(
            """
            SELECT 1 FROM simulation_results
            WHERE user_id = ? AND simulation_id = ? AND decision_score = 100
              AND details_json LIKE ?
            """,
            (uid, sim["simulation_id"], f'%"item_id": "{item_id}"%'),
        ).fetchone()
        if is_correct and already_solved is None:
            new_badges = award_gamification(db, uid, 10, "phish_spotter", "Phish & Scam Spotter")
        db.execute(
            """
            INSERT INTO simulation_results (user_id, simulation_id, decision_score, completion_status, details_json)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                uid,
                sim["simulation_id"],
                100 if is_correct else 0,
                "correct" if is_correct else "needs_review",
                json.dumps({"item_id": item_id, "choice": choice}),
            ),
        )
    db.commit()

    return jsonify({
        "id": item_id,
        "is_correct": is_correct,
        "correct_label": item["correct_label"],
        "red_flags": item["red_flags"],
        "takeaway": item["takeaway"],
        "new_badges": new_badges,
    })


# ---------------------------------------------------------------------------
# 03. Digital Arrest Scam Simulator
# ---------------------------------------------------------------------------

@bp.route("/digital-arrest")
def digital_arrest_page():
    return render_template("digital_arrest.html", scenario=DIGITAL_ARREST_SCENARIO)


@bp.route("/api/digital-arrest/step", methods=["POST"])
@require_csrf
def digital_arrest_step():
    payload = _json_dict()
    if payload is None:
        return jsonify({"error": "JSON payload must be an object."}), 400
    current_node_id = str(payload.get("node_id") or DIGITAL_ARREST_SCENARIO["start_node"])
    choice_id = str(payload.get("choice_id") or "")
    path = payload.get("path") or []
    if not isinstance(path, list):
        path = []

    nodes = DIGITAL_ARREST_SCENARIO["nodes"]
    current_node = nodes.get(current_node_id)
    if current_node is None or current_node.get("terminal"):
        return jsonify({"error": "Invalid simulation state."}), 400

    chosen = next((c for c in current_node.get("choices", []) if c["id"] == choice_id), None)
    if chosen is None:
        return jsonify({"error": "Invalid simulation choice."}), 400

    next_id = chosen["next"]
    next_node = nodes[next_id]
    updated_path = [*path, {"node": current_node_id, "choice": choice_id}]

    new_badges: list[str] = []
    if next_node.get("terminal"):
        db = get_db()
        sim = db.execute("SELECT simulation_id FROM simulations WHERE slug = 'digital-arrest-call'").fetchone()
        user_id = g.user["user_id"] if g.get("user") else None
        if sim is not None:
            db.execute(
                """
                INSERT INTO simulation_results (user_id, simulation_id, decision_score, completion_status, details_json)
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    user_id,
                    sim["simulation_id"],
                    int(next_node["score"]),
                    next_node["status"],
                    json.dumps({"path": updated_path}),
                ),
            )
        if user_id is not None:
            badge_code = "arrest_defender" if next_node["score"] >= 80 else None
            badge_name = "Digital Arrest Defender" if badge_code else None
            pts = 30 if next_node["score"] >= 80 else 10
            new_badges = award_gamification(db, user_id, pts, badge_code, badge_name)
        db.commit()

    return jsonify({
        "node_id": next_id,
        "node": next_node,
        "path": updated_path,
        "new_badges": new_badges,
    })


# ---------------------------------------------------------------------------
# 04. Malicious App Safety Checker
# ---------------------------------------------------------------------------

@bp.route("/app-checker")
def app_checker_page():
    return render_template("app_checker.html", presets=APP_CHECKER_PRESETS)


@bp.route("/api/app-checker/analyze", methods=["POST"])
@require_csrf
def app_checker_analyze():
    payload = _json_dict()
    if payload is None:
        return jsonify({"error": "JSON payload must be an object."}), 400
    if "permissions" in payload and payload["permissions"] is not None and not isinstance(payload["permissions"], list):
        return jsonify({"error": "permissions must be a list of permission strings."}), 400
    if "behaviors" in payload and payload["behaviors"] is not None and not isinstance(payload["behaviors"], list):
        return jsonify({"error": "behaviors must be a list of behavior strings."}), 400
    if looks_like_sensitive_credential(str(payload.get("app_name") or "")) or looks_like_sensitive_credential(
        str(payload.get("developer") or "")
    ):
        return jsonify({"error": "Use fictional app/developer names only; never enter personal IDs or credentials."}), 400

    result = analyze_app_safety(payload)
    db = get_db()
    sim = db.execute("SELECT simulation_id FROM simulations WHERE slug = 'malicious-app-checker'").fetchone()
    if sim is None:
        cur = db.execute(
            """
            INSERT INTO simulations (slug, title, threat_category, scenario_json)
            VALUES ('malicious-app-checker', 'Malicious App Safety Checker', 'malicious_apps', '{}')
            """
        )
        sim_id = cur.lastrowid
    else:
        sim_id = sim["simulation_id"]

    new_badges: list[str] = []
    if g.get("user"):
        uid = g.user["user_id"]
        already_checked = db.execute(
            """
            SELECT 1 FROM simulation_results
            WHERE user_id = ? AND simulation_id = ? AND details_json LIKE ?
            """,
            (uid, sim_id, f'%"app_name": "{result["app_name"]}"%'),
        ).fetchone()
        safety_awareness_score = 100 if result["risk_level"] in ("high", "medium", "low") else 50
        db.execute(
            """
            INSERT INTO simulation_results (user_id, simulation_id, decision_score, completion_status, details_json)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                uid,
                sim_id,
                safety_awareness_score,
                result["risk_level"],
                json.dumps({"app_name": result["app_name"], "risk_score": result["risk_score"]}),
            ),
        )
        pts = 15 if already_checked is None else 0
        new_badges = award_gamification(db, uid, pts, "permission_inspector", "Permission Inspector")
    db.commit()
    result["new_badges"] = new_badges
    return jsonify(result)


# ---------------------------------------------------------------------------
# 05. Cyber Safety Quiz, Scoring & Certificate
# ---------------------------------------------------------------------------

@bp.route("/quiz")
def quiz_page():
    db = get_db()
    cert_status = evaluate_certificate_eligibility(
        db,
        g.user["user_id"] if g.get("user") else None,
        current_app.config,
    )
    history = []
    if g.get("user"):
        rows = db.execute(
            """
            SELECT attempt_id, quiz_type, difficulty, score, total_questions, percentage, duration_seconds, created_at
            FROM quiz_attempts WHERE user_id = ?
            ORDER BY created_at DESC LIMIT 10
            """,
            (g.user["user_id"],),
        ).fetchall()
        history = [dict(r) for r in rows]
    return render_template("quiz.html", cert_status=cert_status, history=history)


@bp.route("/api/quiz/start", methods=["POST"])
@require_csrf
def api_quiz_start():
    db = get_db()
    payload = _json_dict()
    if payload is None:
        return jsonify({"error": "JSON payload must be an object."}), 400
    quiz_type = str(payload.get("quiz_type") or "practice")
    if quiz_type not in ("pre_test", "post_test", "practice", "timed"):
        return jsonify({"error": "Invalid quiz_type"}), 400
    difficulty = str(payload.get("difficulty") or "all")
    if difficulty not in VALID_DIFFICULTIES:
        return jsonify({"error": "Invalid difficulty filter."}), 400
    category = str(payload.get("category") or "all")
    if category not in VALID_CATEGORIES:
        return jsonify({"error": "Invalid category filter."}), 400

    raw_limit = payload.get("limit")
    if raw_limit is None:
        limit = 12 if quiz_type in ("pre_test", "post_test", "timed") else 6
    else:
        if isinstance(raw_limit, bool):
            return jsonify({"error": "Invalid limit parameter."}), 400
        try:
            limit = int(raw_limit)
        except (TypeError, ValueError):
            return jsonify({"error": "limit must be an integer."}), 400
        limit = min(18, max(3, limit))

    quiz_data = prepare_quiz_questions(
        db,
        quiz_type=quiz_type,
        difficulty=difficulty,
        category=category,
        lang=_current_lang(),
        limit=limit,
    )
    if quiz_data["total_questions"] == 0:
        return jsonify({"error": "No questions match the selected topic/difficulty filter."}), 400

    quiz_token = secrets.token_urlsafe(12)
    session["active_quiz"] = {
        "token": quiz_token,
        "user_id": g.user["user_id"] if g.get("user") else None,
        "quiz_type": quiz_type,
        "difficulty": difficulty,
        "category": category,
        "question_ids": [q["question_id"] for q in quiz_data["questions"]],
        "started_at": time.time(),
        "time_limit_seconds": quiz_data["time_limit_seconds"],
    }
    quiz_data["quiz_token"] = quiz_token
    return jsonify(quiz_data)


@bp.route("/api/quiz/submit", methods=["POST"])
@require_csrf
def api_quiz_submit():
    db = get_db()
    payload = _json_dict()
    if payload is None:
        return jsonify({"error": "JSON payload must be an object."}), 400
    active = session.get("active_quiz")
    submitted_token = payload.get("quiz_token")
    current_uid = g.user["user_id"] if g.get("user") else None
    if (
        not isinstance(active, dict)
        or not isinstance(submitted_token, str)
        or active.get("token") != submitted_token
        or active.get("user_id") != current_uid
    ):
        return jsonify({"error": "No active quiz session matches this submission. Please start a fresh quiz."}), 400

    # Prevent stateless cookie replay of a previously submitted quiz_token
    already_used = db.execute(
        "SELECT 1 FROM used_quiz_tokens WHERE token = ?", (submitted_token,)
    ).fetchone()
    if already_used is not None:
        session.pop("active_quiz", None)
        return jsonify({"error": "This quiz token has already been submitted."}), 400
    db.execute("INSERT INTO used_quiz_tokens (token) VALUES (?)", (submitted_token,))

    elapsed = int(max(0, time.time() - float(active.get("started_at", time.time()))))
    time_limit = int(active.get("time_limit_seconds") or 0)
    timed_out = time_limit > 0 and elapsed > (time_limit + 10)  # 10s network grace window

    answers = payload.get("answers") or {}
    if not isinstance(answers, dict):
        answers = {}

    graded = grade_quiz_submission(
        db,
        question_ids=active["question_ids"],
        answers=answers,
        lang=_current_lang(),
    )
    quiz_type = active["quiz_type"]
    user_id = current_uid
    campaign_id = session.get("campaign_id")
    qualifies_for_cert = int(
        (not timed_out)
        and quiz_type in ("post_test", "timed")
        and graded["total_questions"] >= 6
        and active.get("category") == "all"
    )

    db.execute(
        """
        INSERT INTO quiz_attempts (
            user_id, campaign_id, quiz_type, difficulty, score,
            total_questions, percentage, duration_seconds, qualifies_for_cert, topic_breakdown_json
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            user_id,
            campaign_id,
            quiz_type,
            active.get("difficulty", "all"),
            graded["score"],
            graded["total_questions"],
            graded["percentage"],
            elapsed,
            qualifies_for_cert,
            json.dumps(graded["topic_breakdown"]),
        ),
    )

    if campaign_id and user_id:
        col = "pre_score" if quiz_type == "pre_test" else ("post_score" if quiz_type == "post_test" else None)
        if col:
            db.execute(
                f"UPDATE campaign_participants SET {col} = ? WHERE campaign_id = ? AND user_id = ?",
                (graded["percentage"], campaign_id, user_id),
            )

    new_badges: list[str] = []
    if user_id is not None and not timed_out:
        pts = graded["score"] * 5
        badge_code = "baseline_taker" if quiz_type == "pre_test" else ("speed_defender" if quiz_type == "timed" and graded["percentage"] >= 70 else None)
        badge_name = "Baseline Challenger" if badge_code == "baseline_taker" else ("Timed Quiz Defender" if badge_code == "speed_defender" else None)
        new_badges = award_gamification(db, user_id, pts, badge_code, badge_name)

    db.commit()
    session.pop("active_quiz", None)

    cert_status = evaluate_certificate_eligibility(db, user_id, current_app.config)
    pre_post_comparison = None
    if user_id is not None:
        pre_row = db.execute(
            "SELECT AVG(percentage) AS avg_pct FROM quiz_attempts WHERE user_id = ? AND quiz_type = 'pre_test'",
            (user_id,),
        ).fetchone()
        post_row = db.execute(
            "SELECT AVG(percentage) AS avg_pct FROM quiz_attempts WHERE user_id = ? AND quiz_type = 'post_test'",
            (user_id,),
        ).fetchone()
        if pre_row["avg_pct"] is not None and post_row["avg_pct"] is not None:
            pre_post_comparison = compute_pre_post_impact(float(pre_row["avg_pct"]), float(post_row["avg_pct"]))

    return jsonify({
        **graded,
        "quiz_type": quiz_type,
        "duration_seconds": elapsed,
        "timed_out": timed_out,
        "new_badges": new_badges,
        "cert_status": cert_status,
        "pre_post_comparison": pre_post_comparison,
    })


@bp.route("/certificate")
@login_required
def certificate_page():
    db = get_db()
    cert_status = evaluate_certificate_eligibility(db, g.user["user_id"], current_app.config)
    if not cert_status["eligible"] or cert_status["certificate"] is None:
        return render_template("certificate.html", cert_status=cert_status), 403
    return render_template("certificate.html", cert_status=cert_status)


# ---------------------------------------------------------------------------
# 06. Emergency Response & Reporting Guide
# ---------------------------------------------------------------------------

@bp.route("/emergency")
def emergency_page():
    return render_template("emergency.html")


# ---------------------------------------------------------------------------
# 09. Gamification, Personal Impact & Feedback
# ---------------------------------------------------------------------------

@bp.route("/impact")
def impact_page():
    db = get_db()
    # Pseudonym-only leaderboard (privacy by design: never expose emails or real names)
    leaderboard = [
        dict(r)
        for r in db.execute(
            """
            SELECT pseudonym, points, streak_days
            FROM users
            WHERE role = 'learner'
            ORDER BY points DESC, streak_days DESC
            LIMIT 15
            """
        ).fetchall()
    ]
    user_badges = []
    personal_impact = None
    cert_status = evaluate_certificate_eligibility(
        db,
        g.user["user_id"] if g.get("user") else None,
        current_app.config,
    )
    if g.get("user"):
        uid = g.user["user_id"]
        user_badges = [
            dict(r)
            for r in db.execute(
                "SELECT badge_code, badge_name, awarded_at FROM user_badges WHERE user_id = ? ORDER BY awarded_at DESC",
                (uid,),
            ).fetchall()
        ]
        pre_row = db.execute(
            "SELECT AVG(percentage) AS avg_pct FROM quiz_attempts WHERE user_id = ? AND quiz_type = 'pre_test'",
            (uid,),
        ).fetchone()
        post_row = db.execute(
            "SELECT AVG(percentage) AS avg_pct FROM quiz_attempts WHERE user_id = ? AND quiz_type = 'post_test'",
            (uid,),
        ).fetchone()
        if pre_row["avg_pct"] is not None or post_row["avg_pct"] is not None:
            personal_impact = compute_pre_post_impact(
                float(pre_row["avg_pct"] or 0.0),
                float(post_row["avg_pct"] or 0.0),
            )
            personal_impact["has_pre"] = pre_row["avg_pct"] is not None
            personal_impact["has_post"] = post_row["avg_pct"] is not None

    return render_template(
        "impact.html",
        leaderboard=leaderboard,
        user_badges=user_badges,
        personal_impact=personal_impact,
        cert_status=cert_status,
    )


@bp.route("/api/feedback", methods=["POST"])
@require_csrf
def submit_feedback():
    db = get_db()
    payload = _json_dict()
    if payload is None:
        return jsonify({"error": "JSON payload must be an object."}), 400
    raw_rating = payload.get("rating", 5)
    raw_conf = payload.get("confidence_after", 4)
    if isinstance(raw_rating, bool) or isinstance(raw_conf, bool):
        return jsonify({"error": "Rating must be an integer from 1 to 5."}), 400
    try:
        rating = int(raw_rating)
        confidence = int(raw_conf)
    except (TypeError, ValueError):
        return jsonify({"error": "Rating must be an integer from 1 to 5."}), 400
    if not (1 <= rating <= 5 and 1 <= confidence <= 5):
        return jsonify({"error": "Rating and confidence must be between 1 and 5."}), 400

    comments = str(payload.get("comments") or "").strip()[:800]
    if looks_like_sensitive_credential(comments):
        return jsonify({"error": "Please avoid entering personal IDs or credentials in feedback."}), 400

    user_id = g.user["user_id"] if g.get("user") else None
    campaign_id = session.get("campaign_id")
    db.execute(
        """
        INSERT INTO feedback (user_id, campaign_id, rating, confidence_after, comments)
        VALUES (?, ?, ?, ?, ?)
        """,
        (user_id, campaign_id, rating, confidence, comments),
    )
    db.commit()
    return jsonify({"ok": True, "message": "Thank you! Your community feedback was recorded."}), 201


# ---------------------------------------------------------------------------
# 11. Cyber Safety Assistant (FAQ Chatbot)
# ---------------------------------------------------------------------------

@bp.route("/api/assistant", methods=["POST"])
@require_csrf
def api_assistant():
    payload = _json_dict()
    if payload is None:
        return jsonify({"error": "JSON payload must be an object."}), 400
    question = str(payload.get("question") or "")
    return jsonify(answer_safety_faq(question))


# ---------------------------------------------------------------------------
# 07 & 10. Admin Analytics Dashboard & Community Campaign Manager
# ---------------------------------------------------------------------------

def _aggregate_community_analytics(db_conn) -> dict[str, Any]:
    """Compute real database-backed community impact and category breakdown."""
    total_learners = db_conn.execute(
        "SELECT COUNT(*) AS cnt FROM users WHERE role = 'learner'"
    ).fetchone()["cnt"]
    total_attempts = db_conn.execute("SELECT COUNT(*) AS cnt FROM quiz_attempts").fetchone()["cnt"]
    learners_with_quiz = db_conn.execute(
        "SELECT COUNT(DISTINCT user_id) AS cnt FROM quiz_attempts WHERE user_id IS NOT NULL"
    ).fetchone()["cnt"]
    completion_rate = round((learners_with_quiz / total_learners) * 100.0, 1) if total_learners > 0 else 0.0

    pre_row = db_conn.execute(
        "SELECT AVG(percentage) AS avg_pct, COUNT(*) AS cnt FROM quiz_attempts WHERE quiz_type = 'pre_test'"
    ).fetchone()
    post_row = db_conn.execute(
        "SELECT AVG(percentage) AS avg_pct, COUNT(*) AS cnt FROM quiz_attempts WHERE quiz_type = 'post_test'"
    ).fetchone()
    pre_avg = float(pre_row["avg_pct"] or 0.0)
    post_avg = float(post_row["avg_pct"] or 0.0)
    impact = compute_pre_post_impact(pre_avg, post_avg)

    # Aggregate misunderstood categories from topic_breakdown_json
    cat_totals: dict[str, dict[str, int]] = {}
    for row in db_conn.execute("SELECT topic_breakdown_json FROM quiz_attempts").fetchall():
        try:
            tb = json.loads(row["topic_breakdown_json"] or "{}")
        except json.JSONDecodeError:
            continue
        for cat, counts in tb.items():
            if isinstance(counts, dict):
                b = cat_totals.setdefault(cat, {"correct": 0, "total": 0})
                b["correct"] += int(counts.get("correct", 0))
                b["total"] += int(counts.get("total", 0))

    category_stats = []
    for cat, counts in cat_totals.items():
        acc = round((counts["correct"] / counts["total"]) * 100.0, 1) if counts["total"] > 0 else 0.0
        category_stats.append({
            "category": cat,
            "accuracy_pct": acc,
            "error_rate_pct": round(100.0 - acc, 1),
            "attempts": counts["total"],
        })
    category_stats.sort(key=lambda item: item["accuracy_pct"])

    fb_row = db_conn.execute(
        "SELECT AVG(rating) AS avg_rating, AVG(confidence_after) AS avg_conf, COUNT(*) AS cnt FROM feedback"
    ).fetchone()

    certs_issued = db_conn.execute("SELECT COUNT(*) AS cnt FROM certificates").fetchone()["cnt"]
    total_attendance = db_conn.execute(
        "SELECT COALESCE(SUM(recorded_attendance), 0) AS total FROM campaigns"
    ).fetchone()["total"]

    return {
        "total_learners": total_learners,
        "total_quiz_attempts": total_attempts,
        "quiz_completion_rate": completion_rate,
        "pre_test_count": int(pre_row["cnt"]),
        "post_test_count": int(post_row["cnt"]),
        "impact": impact,
        "category_stats": category_stats,
        "avg_feedback_rating": round(float(fb_row["avg_rating"] or 0.0), 2),
        "avg_confidence_after": round(float(fb_row["avg_conf"] or 0.0), 2),
        "feedback_count": int(fb_row["cnt"]),
        "certificates_issued": certs_issued,
        "campaign_attendance_total": int(total_attendance),
    }


@bp.route("/admin")
@admin_required
def admin_dashboard():
    db = get_db()
    analytics = _aggregate_community_analytics(db)
    campaigns = [
        dict(r)
        for r in db.execute(
            "SELECT * FROM campaigns ORDER BY event_date DESC, created_at DESC"
        ).fetchall()
    ]
    recent_feedback = [
        dict(r)
        for r in db.execute(
            """
            SELECT f.rating, f.confidence_after, f.comments, f.submitted_at, COALESCE(u.pseudonym, 'Guest') AS pseudonym
            FROM feedback f LEFT JOIN users u ON u.user_id = f.user_id
            ORDER BY f.submitted_at DESC LIMIT 10
            """
        ).fetchall()
    ]
    return render_template(
        "admin.html",
        analytics=analytics,
        campaigns=campaigns,
        recent_feedback=recent_feedback,
    )


@bp.route("/api/admin/analytics")
@admin_required
def api_admin_analytics():
    db = get_db()
    return jsonify(_aggregate_community_analytics(db))


@bp.route("/api/admin/campaigns", methods=["POST"])
@admin_required
@require_csrf
def create_campaign():
    db = get_db()
    if request.is_json:
        payload = _json_dict()
        if payload is None:
            return jsonify({"error": "JSON payload must be an object."}), 400
    else:
        payload = request.form
    name = str(payload.get("campaign_name") or "").strip()
    location = str(payload.get("location") or "").strip()
    event_date = str(payload.get("event_date") or "").strip()
    target_module = str(payload.get("target_module") or "all").strip()
    notes = str(payload.get("notes") or "").strip()
    try:
        expected = max(1, int(payload.get("expected_participants") or 30))
    except (TypeError, ValueError):
        expected = 30

    if not name or not location or not event_date:
        return jsonify({"error": "Campaign name, location, and event date are required."}), 400

    code = f"CS-{secrets.token_hex(3).upper()}"
    cur = db.execute(
        """
        INSERT INTO campaigns (
            campaign_code, campaign_name, location, event_date,
            target_module, expected_participants, notes, created_by
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (code, name, location, event_date, target_module, expected, notes, g.user["user_id"]),
    )
    db.commit()
    return jsonify({
        "campaign_id": cur.lastrowid,
        "campaign_code": code,
        "campaign_name": name,
        "join_url": url_for("main.campaign_entry", campaign_code=code, _external=True),
        "qr_url": url_for("main.campaign_qr_png", campaign_code=code),
    }), 201


@bp.route("/api/admin/campaigns/<int:campaign_id>/attendance", methods=["POST"])
@admin_required
@require_csrf
def record_campaign_attendance(campaign_id: int):
    db = get_db()
    campaign = db.execute("SELECT * FROM campaigns WHERE campaign_id = ?", (campaign_id,)).fetchone()
    if campaign is None:
        return jsonify({"error": "Campaign not found."}), 404

    if request.is_json:
        payload = _json_dict()
        if payload is None:
            return jsonify({"error": "JSON payload must be an object."}), 400
    else:
        payload = request.form
    attendee_label = str(payload.get("attendee_label") or f"Participant-{secrets.randbelow(900)+100}").strip()[:60]
    pre_score = payload.get("pre_score")
    post_score = payload.get("post_score")
    try:
        pre_val = float(pre_score) if pre_score not in (None, "") else None
        post_val = float(post_score) if post_score not in (None, "") else None
    except (TypeError, ValueError):
        return jsonify({"error": "pre_score and post_score must be valid numbers between 0 and 100."}), 400

    for val in (pre_val, post_val):
        if val is not None and (not math.isfinite(val) or val < 0.0 or val > 100.0):
            return jsonify({"error": "Scores must be finite values between 0 and 100."}), 400

    db.execute(
        """
        INSERT INTO campaign_participants (campaign_id, attendee_label, pre_score, post_score)
        VALUES (?, ?, ?, ?)
        """,
        (campaign_id, attendee_label, pre_val, post_val),
    )
    db.execute(
        "UPDATE campaigns SET recorded_attendance = recorded_attendance + 1 WHERE campaign_id = ?",
        (campaign_id,),
    )
    db.commit()
    return jsonify({"ok": True, "recorded_attendance": int(campaign["recorded_attendance"]) + 1}), 201


@bp.route("/admin/campaigns/<campaign_code>/qr.png")
@admin_required
def campaign_qr_png(campaign_code: str):
    db = get_db()
    camp = db.execute("SELECT campaign_code FROM campaigns WHERE campaign_code = ?", (campaign_code,)).fetchone()
    if camp is None:
        abort(404)
    target_url = url_for("main.campaign_entry", campaign_code=campaign_code, _external=True)
    img = qrcode.make(target_url)
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    buf.seek(0)
    return send_file(buf, mimetype="image/png", download_name=f"{campaign_code}_qr.png")


@bp.route("/admin/campaigns/<int:campaign_id>/export.csv")
@admin_required
def export_campaign_csv(campaign_id: int):
    db = get_db()
    camp = db.execute("SELECT * FROM campaigns WHERE campaign_id = ?", (campaign_id,)).fetchone()
    if camp is None:
        abort(404)
    participants = db.execute(
        """
        SELECT attendee_label, pre_score, post_score, checked_in_at
        FROM campaign_participants WHERE campaign_id = ?
        ORDER BY checked_in_at ASC
        """,
        (campaign_id,),
    ).fetchall()

    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["Campaign Code", "Campaign Name", "Location", "Event Date", "Recorded Attendance"])
    writer.writerow([
        _csv_safe(camp["campaign_code"]),
        _csv_safe(camp["campaign_name"]),
        _csv_safe(camp["location"]),
        _csv_safe(camp["event_date"]),
        camp["recorded_attendance"],
    ])
    writer.writerow([])
    writer.writerow(["Attendee Label (Pseudonym)", "Pre-Test Score (%)", "Post-Test Score (%)", "Checked In At"])
    for p in participants:
        writer.writerow([_csv_safe(p["attendee_label"]), p["pre_score"], p["post_score"], p["checked_in_at"]])

    return Response(
        output.getvalue(),
        mimetype="text/csv",
        headers={"Content-Disposition": f"attachment; filename=campaign_{camp['campaign_code']}_report.csv"},
    )


@bp.route("/campaign/<campaign_code>")
def campaign_entry(campaign_code: str):
    """Landing URL encoded in campaign QR codes; tracks campaign context cleanly."""
    db = get_db()
    camp = db.execute("SELECT * FROM campaigns WHERE campaign_code = ?", (campaign_code,)).fetchone()
    if camp is None:
        return redirect(url_for("main.index"))
    session["campaign_id"] = camp["campaign_id"]
    session["campaign_code"] = camp["campaign_code"]
    target = camp["target_module"]
    if target and target != "all":
        return redirect(url_for("main.learn_page") + f"#mod-{target}")
    return redirect(url_for("main.quiz_page"))


@bp.route("/api/admin/reset-link", methods=["POST"])
@admin_required
@require_csrf
def admin_generate_reset_link():
    """Allow coordinators to issue a 30-minute single-use reset link for learner accounts."""
    payload = _json_dict()
    if payload is None:
        return jsonify({"error": "JSON payload must be an object."}), 400
    email = str(payload.get("email") or "").strip().lower()
    if "@" not in email:
        return jsonify({"error": "Please enter a valid learner email address."}), 400

    db = get_db()
    user = db.execute("SELECT user_id, email, role FROM users WHERE email = ?", (email,)).fetchone()
    if user is None:
        return jsonify({"error": "No user account found for that email."}), 404
    if user["role"] != "learner":
        return jsonify({"error": "Admin passwords cannot be reset here; update via host environment variables or CLI."}), 403

    raw_token = create_password_reset_token(db, user["user_id"], ttl_minutes=30)
    reset_url = url_for("main.reset_password_page", token=raw_token, _external=True)
    return jsonify({
        "ok": True,
        "email": user["email"],
        "reset_url": reset_url,
        "expires_minutes": 30,
    }), 201
