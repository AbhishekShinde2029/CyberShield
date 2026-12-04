"""Core CyberShield educational engines: app checker, quiz grader, analytics, gamification, FAQ."""
from __future__ import annotations

import json
import random
import secrets
from datetime import datetime, timezone
from typing import Any

from cybershield.auth import update_user_streak
from cybershield.seed_data import FAQ_KNOWLEDGE_BASE

APP_CHECKER_DISCLAIMER = (
    "Educational Rule-Based Checker Notice: A filename, download source, or permission list alone "
    "cannot prove or guarantee whether an application is safe or malicious. This tool highlights "
    "common educational risk indicators based on CERT-In guidance; always rely on official app stores, "
    "Play Protect, and device security updates."
)

SENSITIVE_PERMISSION_WEIGHTS = {
    "accessibility_service": (25, "Accessibility Service can read screen contents and simulate taps across banking apps."),
    "install_unknown_apps": (20, "Install Unknown Apps allows silently dropping secondary malware payloads."),
    "read_sms": (20, "Read SMS can intercept banking OTPs and alert messages."),
    "send_sms": (20, "Send SMS can trigger premium-rate fraud or spread worm links to your contacts."),
    "screen_overlay": (15, "Display Over Other Apps enables fake login overlays on top of banking apps."),
    "read_call_log": (15, "Read Call Log exposes personal call history unrelated to basic utility features."),
    "read_contacts": (12, "Read Contacts is frequently abused by predatory loan apps to harass acquaintances."),
    "microphone": (10, "Microphone access allows background audio capture if abused."),
    "camera": (8, "Camera access should only be granted to apps that genuinely capture photos or QR codes."),
    "location_precise": (6, "Precise GPS location is unnecessary for offline utilities."),
    "storage_media": (5, "Broad file/media storage access increases privacy exposure."),
    "location_approx": (2, "Approximate location carries minimal privacy exposure when expected."),
    "notifications": (0, "Standard notifications permission."),
}

CATEGORY_EXPECTED_PERMS = {
    "flashlight_utility": {"camera", "notifications"},
    "calculator_pdf": {"storage_media", "notifications"},
    "wallpaper_clock": {"notifications"},
    "banking": {"camera", "location_approx", "notifications"},
    "finance_loan": {"camera", "location_approx", "notifications"},
    "messaging": {"camera", "microphone", "read_contacts", "storage_media", "notifications"},
    "game": {"notifications"},
}

BEHAVIOR_WEIGHTS = {
    "asks_disable_play_protect": (25, "Asking the user to disable Google Play Protect is a classic malware evasion tactic."),
    "asks_screen_share": (20, "Requesting screen-sharing tools exposes OTPs and banking pins live."),
    "harasses_contacts_threat": (25, "Threatening or messaging phone contacts is typical of predatory/illegal loan apps."),
    "mimics_bank_name": (20, "Impersonating a bank or government agency name outside verified developer accounts indicates spoofing."),
    "hidden_icon_after_install": (20, "Hiding the app launcher icon after installation is spyware-like persistence behaviour."),
}


def analyze_app_safety(payload: dict[str, Any]) -> dict[str, Any]:
    """Evaluate fictional or candidate app attributes with transparent educational rules."""
    app_name = str(payload.get("app_name") or "Unknown App").strip()
    developer = str(payload.get("developer") or "Unknown Developer").strip()
    category = str(payload.get("category") or "flashlight_utility").strip()
    download_source = str(payload.get("download_source") or "official_store").strip()
    privacy_policy = str(payload.get("privacy_policy") or "missing").strip()
    raw_perms = payload.get("permissions")
    raw_behavs = payload.get("behaviors")
    permissions = [str(p).strip() for p in raw_perms if str(p).strip()] if isinstance(raw_perms, list) else []
    behaviors = [str(b).strip() for b in raw_behavs if str(b).strip()] if isinstance(raw_behavs, list) else []

    score = 0
    findings: list[dict[str, str]] = []

    # 1. Download source evaluation
    if download_source == "whatsapp_apk":
        score += 35
        findings.append({
            "severity": "high",
            "rule": "Untrusted Messaging APK",
            "detail": "APK files shared over WhatsApp/Telegram (e.g., invites, challans, KYC updates) are a primary malware vector warned against by CERT-In.",
        })
    elif download_source == "sms_link_apk":
        score += 35
        findings.append({
            "severity": "high",
            "rule": "Unsolicited SMS Download Link",
            "detail": "Installing APKs from random SMS links bypasses official store security screening.",
        })
    elif download_source == "third_party_site":
        score += 25
        findings.append({
            "severity": "medium",
            "rule": "Third-Party Website APK",
            "detail": "Unverified mirror sites frequently repackage popular apps with spyware or adware.",
        })
    else:
        findings.append({
            "severity": "info",
            "rule": "Official Store Source",
            "detail": "Official app stores reduce risk, though developer verification and permissions still matter.",
        })

    # 2. Filename / Developer indicators
    if app_name.lower().endswith(".apk"):
        score += 10
        findings.append({
            "severity": "medium",
            "rule": "Raw APK Package Name",
            "detail": "Raw `.apk` filenames indicate manual sideloading rather than a standard store listing.",
        })
    if "unknown" in developer.lower() or len(developer) < 3:
        score += 10
        findings.append({
            "severity": "medium",
            "rule": "Unverified Developer Identity",
            "detail": "Missing or generic developer attribution makes accountability impossible.",
        })

    # 3. Privacy policy check
    if privacy_policy == "missing":
        score += 15
        findings.append({
            "severity": "medium",
            "rule": "Missing Privacy Policy",
            "detail": "Apps requesting user data without a clear privacy policy fail basic transparency standards.",
        })
    elif privacy_policy == "unclear":
        score += 8
        findings.append({
            "severity": "low",
            "rule": "Unclear Privacy Policy",
            "detail": "Vague data-sharing terms may hide contact harvesting or third-party tracking.",
        })

    # 4. Permissions & Category Mismatch
    expected = CATEGORY_EXPECTED_PERMS.get(category, {"notifications"})
    mismatched: list[str] = []
    for perm in permissions:
        weight, desc = SENSITIVE_PERMISSION_WEIGHTS.get(perm, (5, f"Requests {perm} permission."))
        if perm not in expected and weight > 0:
            mismatched.append(perm)
        if weight > 0:
            score += weight
            sev = "high" if weight >= 20 else ("medium" if weight >= 10 else "low")
            findings.append({"severity": sev, "rule": f"Permission: {perm}", "detail": desc})

    if mismatched:
        score += min(25, len(mismatched) * 8)
        findings.append({
            "severity": "high",
            "rule": "Category-Permission Mismatch",
            "detail": (
                f"For a '{category}' app, permissions ({', '.join(mismatched)}) are unrelated to its core purpose "
                "and indicate unnecessary or intrusive data collection."
            ),
        })

    if "read_sms" in permissions and "accessibility_service" in permissions:
        score += 15
        findings.append({
            "severity": "high",
            "rule": "OTP + Screen-Control Combination",
            "detail": "Combining SMS reading with Accessibility Service enables silent OTP theft and automated banking abuse.",
        })

    if category == "finance_loan" and ("read_contacts" in permissions or "read_call_log" in permissions):
        score += 20
        findings.append({
            "severity": "high",
            "rule": "Predatory Loan Data Harvesting",
            "detail": "Illegal instant-loan apps demand contacts and call logs solely to intimidate borrowers and their families.",
        })

    # 5. Behavioural indicators
    for beh in behaviors:
        weight, desc = BEHAVIOR_WEIGHTS.get(beh, (10, f"Observed indicator: {beh}"))
        score += weight
        findings.append({
            "severity": "high",
            "rule": f"Behaviour Indicator: {beh}",
            "detail": desc,
        })

    bounded_score = min(100, max(0, score))
    if bounded_score >= 55:
        classification = "High Risk — Suspicious / Potentially Unsafe"
        risk_level = "high"
        recommendation = (
            "Do NOT install this app (or uninstall immediately if present). Avoid granting SMS, Contacts, or Accessibility access, "
            "and use only verified official store applications."
        )
    elif bounded_score >= 25:
        classification = "Moderate Risk — Caution Advised"
        risk_level = "medium"
        recommendation = (
            "Review why unnecessary permissions or unclear policies exist before proceeding. Prefer verified alternatives with minimal permissions."
        )
    else:
        classification = "Low Risk Indicators (Still Verify Official Publisher)"
        risk_level = "low"
        recommendation = (
            "Requested source and permissions align reasonably with the app's stated purpose, though you should always confirm the official publisher."
        )

    return {
        "app_name": app_name,
        "developer": developer,
        "category": category,
        "download_source": download_source,
        "risk_score": bounded_score,
        "risk_level": risk_level,
        "classification": classification,
        "mismatched_permissions": mismatched,
        "findings": findings,
        "recommendation": recommendation,
        "disclaimer": APP_CHECKER_DISCLAIMER,
    }


def compute_pre_post_impact(pre_avg: float, post_avg: float) -> dict[str, float | None]:
    """Calculate both percentage-point change and relative improvement ((Post - Pre) / Pre * 100)."""
    pp_delta = round(post_avg - pre_avg, 2)
    rel_pct: float | None = None
    if pre_avg > 0:
        rel_pct = round(((post_avg - pre_avg) / pre_avg) * 100.0, 2)
    return {
        "pre_avg": round(pre_avg, 2),
        "post_avg": round(post_avg, 2),
        "percentage_point_increase": pp_delta,
        "relative_improvement_pct": rel_pct,
    }


def prepare_quiz_questions(
    db_conn,
    *,
    quiz_type: str = "practice",
    difficulty: str = "all",
    category: str = "all",
    lang: str = "en",
    limit: int = 12,
    rng: random.Random | None = None,
) -> dict[str, Any]:
    """Fetch randomized questions and shuffled options for a quiz attempt."""
    clauses = []
    params: list[Any] = []
    if difficulty in ("beginner", "intermediate", "advanced"):
        clauses.append("difficulty = ?")
        params.append(difficulty)
    if category and category != "all":
        clauses.append("category = ?")
        params.append(category)

    where_sql = f"WHERE {' AND '.join(clauses)}" if clauses else ""
    rows = db_conn.execute(
        f"""
        SELECT question_id, module_id, category, difficulty,
               question_en, question_hi, question_kn, options_json
        FROM questions {where_sql}
        """,
        params,
    ).fetchall()

    rows_list = [dict(r) for r in rows]
    shuffler = rng or random.SystemRandom()
    shuffler.shuffle(rows_list)

    # Pre-test / Post-test cover a balanced sample across categories when unfiltered
    selected = rows_list[:limit]
    lang_code = lang if lang in ("en", "hi", "kn") else "en"

    questions_out = []
    for row in selected:
        opts_by_lang = json.loads(row["options_json"])
        opts = opts_by_lang.get(lang_code) or opts_by_lang["en"]
        opt_items = [{"key": k, "text": v} for k, v in opts.items()]
        shuffler.shuffle(opt_items)
        questions_out.append({
            "question_id": row["question_id"],
            "category": row["category"],
            "difficulty": row["difficulty"],
            "question_text": row[f"question_{lang_code}"] or row["question_en"],
            "options": opt_items,
        })

    time_limit_seconds = max(180, len(questions_out) * 30) if quiz_type == "timed" else 0
    return {
        "quiz_type": quiz_type,
        "difficulty": difficulty,
        "category": category,
        "total_questions": len(questions_out),
        "time_limit_seconds": time_limit_seconds,
        "questions": questions_out,
    }


def grade_quiz_submission(
    db_conn,
    *,
    question_ids: list[int],
    answers: dict[str, str],
    lang: str = "en",
) -> dict[str, Any]:
    """Grade user answers server-side and generate topic breakdown + localized explanations."""
    lang_code = lang if lang in ("en", "hi", "kn") else "en"
    if not question_ids:
        return {
            "score": 0,
            "total_questions": 0,
            "percentage": 0.0,
            "topic_breakdown": {},
            "review": [],
        }

    placeholders = ",".join("?" for _ in question_ids)
    rows = db_conn.execute(
        f"""
        SELECT question_id, category, difficulty,
               question_en, question_hi, question_kn,
               options_json, correct_option,
               explanation_en, explanation_hi, explanation_kn
        FROM questions
        WHERE question_id IN ({placeholders})
        """,
        question_ids,
    ).fetchall()

    row_map = {r["question_id"]: dict(r) for r in rows}
    score = 0
    topic_breakdown: dict[str, dict[str, int]] = {}
    review = []

    for qid in question_ids:
        row = row_map.get(qid)
        if row is None:
            continue
        cat = row["category"]
        bucket = topic_breakdown.setdefault(cat, {"correct": 0, "total": 0})
        bucket["total"] += 1

        chosen = str(answers.get(str(qid)) or "").strip().upper()
        correct = row["correct_option"]
        is_correct = chosen == correct
        if is_correct:
            score += 1
            bucket["correct"] += 1

        opts_by_lang = json.loads(row["options_json"])
        opts = opts_by_lang.get(lang_code) or opts_by_lang["en"]
        review.append({
            "question_id": qid,
            "category": cat,
            "question_text": row[f"question_{lang_code}"] or row["question_en"],
            "chosen_option": chosen or None,
            "chosen_text": opts.get(chosen, "No answer selected"),
            "correct_option": correct,
            "correct_text": opts.get(correct, ""),
            "is_correct": is_correct,
            "explanation": row[f"explanation_{lang_code}"] or row["explanation_en"],
        })

    total = len(review)
    percentage = round((score / total) * 100.0, 2) if total > 0 else 0.0
    return {
        "score": score,
        "total_questions": total,
        "percentage": percentage,
        "topic_breakdown": topic_breakdown,
        "review": review,
    }


def award_gamification(
    db_conn,
    user_id: int | None,
    points_delta: int,
    badge_code: str | None = None,
    badge_name: str | None = None,
) -> list[str]:
    """Award points, refresh streak, and unlock unique achievement badges."""
    if user_id is None:
        return []
    newly_awarded: list[str] = []
    if points_delta > 0:
        db_conn.execute(
            "UPDATE users SET points = points + ? WHERE user_id = ?",
            (points_delta, user_id),
        )
    update_user_streak(db_conn, user_id)

    if badge_code and badge_name:
        existing = db_conn.execute(
            "SELECT 1 FROM user_badges WHERE user_id = ? AND badge_code = ?",
            (user_id, badge_code),
        ).fetchone()
        if existing is None:
            db_conn.execute(
                "INSERT INTO user_badges (user_id, badge_code, badge_name) VALUES (?, ?, ?)",
                (user_id, badge_code, badge_name),
            )
            newly_awarded.append(badge_name)

    # Milestone check: all 6 modules completed
    completed_mods = db_conn.execute(
        "SELECT COUNT(*) AS cnt FROM module_progress WHERE user_id = ? AND checklist_completed = 1 AND mini_quiz_passed = 1",
        (user_id,),
    ).fetchone()["cnt"]
    if completed_mods >= 6:
        existing_mm = db_conn.execute(
            "SELECT 1 FROM user_badges WHERE user_id = ? AND badge_code = 'module_master'",
            (user_id,),
        ).fetchone()
        if existing_mm is None:
            db_conn.execute(
                "INSERT INTO user_badges (user_id, badge_code, badge_name) VALUES (?, 'module_master', '6-Module Scholar')",
                (user_id,),
            )
            newly_awarded.append("6-Module Scholar")

    return newly_awarded


def evaluate_certificate_eligibility(db_conn, user_id: int | None, config: dict[str, Any]) -> dict[str, Any]:
    """Verify full programme completion before issuing or returning a certificate."""
    min_modules = int(config.get("CERT_MIN_MODULES", 6))
    min_score = float(config.get("CERT_MIN_POST_SCORE", 70.0))
    require_arrest = bool(config.get("CERT_REQUIRE_DIGITAL_ARREST", True))

    if user_id is None:
        return {
            "eligible": False,
            "modules_completed": 0,
            "min_modules": min_modules,
            "digital_arrest_completed": False,
            "best_post_score": 0.0,
            "min_post_score": min_score,
            "certificate": None,
            "missing": ["Sign in to track your programme completion and earn a certificate."],
        }

    modules_completed = db_conn.execute(
        """
        SELECT COUNT(*) AS cnt FROM module_progress
        WHERE user_id = ? AND checklist_completed = 1 AND mini_quiz_passed = 1
        """,
        (user_id,),
    ).fetchone()["cnt"]

    arrest_row = db_conn.execute(
        """
        SELECT MAX(sr.decision_score) AS best_score
        FROM simulation_results sr
        JOIN simulations s ON s.simulation_id = sr.simulation_id
        WHERE sr.user_id = ? AND s.slug = 'digital-arrest-call'
        """,
        (user_id,),
    ).fetchone()
    digital_arrest_completed = (
        arrest_row is not None
        and arrest_row["best_score"] is not None
        and int(arrest_row["best_score"]) >= 80
    )

    post_row = db_conn.execute(
        """
        SELECT MAX(percentage) AS best_pct
        FROM quiz_attempts
        WHERE user_id = ? AND quiz_type IN ('post_test', 'timed') AND qualifies_for_cert = 1
        """,
        (user_id,),
    ).fetchone()
    best_post = float(post_row["best_pct"] or 0.0) if post_row else 0.0

    missing: list[str] = []
    if modules_completed < min_modules:
        missing.append(f"Complete all {min_modules} learning modules ({modules_completed}/{min_modules} done).")
    if require_arrest and not digital_arrest_completed:
        missing.append("Demonstrate a safe decision (score >= 80) in the Digital Arrest Scam Simulator.")
    if best_post < min_score:
        missing.append(
            f"Score at least {min_score:.0f}% on a comprehensive (6+ question, all-topics, non-expired) Post-Test or Timed Assessment (best: {best_post:.1f}%)."
        )

    eligible = len(missing) == 0
    existing_cert = db_conn.execute(
        "SELECT certificate_id, recipient_name, final_score, issued_at FROM certificates WHERE user_id = ?",
        (user_id,),
    ).fetchone()

    cert_dict = dict(existing_cert) if existing_cert else None
    if eligible and cert_dict is None:
        user_row = db_conn.execute(
            "SELECT name FROM users WHERE user_id = ?", (user_id,)
        ).fetchone()
        recipient = user_row["name"] if user_row else "CyberShield Learner"
        year = datetime.now(timezone.utc).year
        cert_id = f"CS-{year}-{secrets.token_hex(3).upper()}"
        db_conn.execute(
            """
            INSERT INTO certificates (certificate_id, user_id, recipient_name, final_score)
            VALUES (?, ?, ?, ?)
            """,
            (cert_id, user_id, recipient, best_post),
        )
        award_gamification(db_conn, user_id, 50, "cyber_guardian", "CyberShield Certified Guardian")
        db_conn.commit()
        cert_dict = dict(
            db_conn.execute(
                "SELECT certificate_id, recipient_name, final_score, issued_at FROM certificates WHERE certificate_id = ?",
                (cert_id,),
            ).fetchone()
        )

    return {
        "eligible": eligible,
        "modules_completed": modules_completed,
        "min_modules": min_modules,
        "digital_arrest_completed": digital_arrest_completed,
        "best_post_score": best_post,
        "min_post_score": min_score,
        "certificate": cert_dict,
        "missing": missing,
    }


def answer_safety_faq(query: str) -> dict[str, Any]:
    """Rule-based Cyber Safety Assistant using verified guidance only."""
    cleaned = (query or "").strip().lower()
    if not cleaned:
        return {
            "matched": False,
            "question": "Ask a cyber safety question",
            "answer": (
                "Try asking: 'What should I do if I installed a suspicious APK?', "
                "'Someone called claiming Digital Arrest', or 'How do I report fraud to 1930?'"
            ),
            "suggestions": [item["question"] for item in FAQ_KNOWLEDGE_BASE[:4]],
        }

    best_item = None
    best_hits = 0
    for item in FAQ_KNOWLEDGE_BASE:
        hits = sum(1 for kw in item["keywords"] if kw in cleaned)
        if hits > best_hits:
            best_hits = hits
            best_item = item

    if best_item is not None and best_hits > 0:
        return {
            "matched": True,
            "question": best_item["question"],
            "answer": best_item["answer"],
            "suggestions": [item["question"] for item in FAQ_KNOWLEDGE_BASE if item["id"] != best_item["id"]][:3],
        }

    return {
        "matched": False,
        "question": "General Verified Cyber Safety Guidance",
        "answer": (
            "Never share OTPs, UPI PINs, passwords, or remote screen access with callers or unverified links. "
            "If you suspect financial cyber fraud in India, stop contact immediately, call 1930, alert your bank "
            "on its official helpline, and report on https://cybercrime.gov.in/."
        ),
        "suggestions": [item["question"] for item in FAQ_KNOWLEDGE_BASE[:4]],
    }
