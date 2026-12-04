# CyberShield — Community Cyber Safety & Awareness Platform

An interactive, multilingual, community-ready web application built with **Python Flask**, **SQLite / MySQL-compatible schema**, and **accessible responsive HTML/CSS/JavaScript** to educate citizens on **Phishing**, **Digital Arrest Scams**, and **Malicious Applications**.

## Key Implemented Features

### Core Features (01–06)
1. **Interactive Cyber Awareness Learning (`/learn`)**: 6 structured modules (*Phishing & Suspicious Links*, *Digital Arrest & Impersonation Scams*, *Malicious APKs & Unsafe Permissions*, *OTP/UPI/Banking Fraud*, *Social Media & Identity Theft*, *Password Security & 2FA*) with fictional examples, safety checklists, practical takeaways, and mini-quizzes.
2. **Scam Detection Challenge (`/scam-challenge`)**: Simulated SMS, WhatsApp, Email, and UPI messages where learners classify each as `Safe`, `Suspicious`, or `Scam` and review missed red flags.
3. **Digital Arrest Scam Simulator (`/digital-arrest`)**: Multi-branching simulated impersonation video call demonstrating why Indian law has no concept of "Digital Arrest" via video call.
4. **Malicious App Safety Checker (`/app-checker`)**: Rule-based educational permission and behaviour inspector with category-permission mismatch alerts (e.g., flashlight asking for SMS & contacts) and explicit scope disclaimer.
5. **Cyber Safety Quiz & Gated Certificate (`/quiz`, `/certificate`)**: Randomized question & option ordering, difficulty filters (`beginner`/`intermediate`/`advanced`), timed mode, topic breakdown, Pre-Test vs Post-Test comparison, and completion certificate awarded strictly after completing all 6 modules + Digital Arrest Simulator + >=70% Post-Test.
6. **Emergency Response & Reporting Guide (`/emergency`)**: Immediate 6-step checklist guiding victims to **1930** and **https://cybercrime.gov.in/** without pretending to file police complaints itself.

### Advanced Features (07–11)
7. **Community Awareness Analytics (`/admin`)**: Real database-driven metrics for participants, completion rate, Pre-Test vs Post-Test averages, relative improvement `((Post - Pre)/Pre)*100` & percentage-point delta, and misunderstood categories (offline Canvas charts).
8. **Multilingual & Accessible UI**: Full **English**, **Hindi (हिन्दी)**, and **Kannada (ಕನ್ನಡ)** translations, Large Text toggle, High Contrast toggle, and Web Speech API "Read Aloud" voice narration.
9. **Gamification (`/impact`)**: Points, daily streaks, achievement badges, and a privacy-preserving **pseudonym-only leaderboard**.
10. **Community Campaign Manager (`/admin`)**: Create outreach campaigns, generate downloadable **QR code PNGs** pointing directly to campaign landing routes (`/campaign/<code>`), check in attendees, and export **CSV participation reports**.
11. **Cyber Safety Assistant**: Floating rule-based FAQ assistant answering verified safety questions (e.g., suspicious APK recovery, Digital Arrest legality, UPI PIN rule, 1930 reporting).

## Quick Start (Windows PowerShell)

```powershell
cd "C:\Users\Abhishek Shinde\.gemini\antigravity\scratch\cybershield"
$env:CYBERSHIELD_ADMIN_EMAIL = "your-coordinator@example.com"
$env:CYBERSHIELD_ADMIN_PASSWORD = "UseAStrongUniquePassword123!"
.venv\Scripts\python.exe app.py
```

Open **http://127.0.0.1:5050** in your browser.

### Admin Account Configuration (Environment Variables)
CyberShield ships with **no default admin password**. Admin accounts are provisioned only from environment variables (`CYBERSHIELD_ADMIN_EMAIL` and `CYBERSHIELD_ADMIN_PASSWORD`) or via the local CLI helper:

```powershell
.venv\Scripts\python.exe scripts/create_admin.py --email your-coordinator@example.com
```

For production deployment (Render, PythonAnywhere, or college server), always configure `CYBERSHIELD_SECRET_KEY`, `CYBERSHIELD_ADMIN_EMAIL`, `CYBERSHIELD_ADMIN_PASSWORD`, and `CYBERSHIELD_HTTPS=1` in your host environment settings (see `.env.example`).

### Deploying on Render
1. Push this repository to GitHub (`render.yaml` and `Procfile` are already included).
2. In Render, select **New + -> Web Service** (or **Blueprint**) connected to your repository:
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn --workers 1 --threads 4 --bind 0.0.0.0:$PORT app:app`
   - **Health Check Path:** `/healthz`
3. Set `CYBERSHIELD_ADMIN_EMAIL` and `CYBERSHIELD_ADMIN_PASSWORD` (plus `CYBERSHIELD_SECRET_KEY`, `CYBERSHIELD_HTTPS=1`, `CYBERSHIELD_TRUST_PROXY=1`) in Render **Environment Variables**.

*(Learner registration at `/auth` always assigns `role='learner'`.)*

## MySQL Support
SQLite runs zero-config out of the box via `database/schema_sqlite.sql`. The matching production MySQL 8+ DDL with foreign keys and indexes is provided in `database/schema_mysql.sql`.

## Running Tests & Verification

```powershell
.venv\Scripts\python.exe -m pytest -v
.venv\Scripts\python.exe scripts/smoke_check.py
.venv\Scripts\python.exe scripts/verify_docs.py
```
