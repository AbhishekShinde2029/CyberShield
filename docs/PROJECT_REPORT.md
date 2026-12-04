# CyberShield — Community Cyber Safety & Awareness Platform
## Project Report & Technical Documentation

---

## 1. Abstract & Problem Statement

### Abstract
The rapid growth of digital technologies, instant UPI payments, and messaging applications has exposed citizens—especially students, senior citizens, rural communities, and first-time smartphone users—to escalating cyber threats. Attackers routinely exploit limited digital literacy using phishing links, fabricated "Digital Arrest" impersonation video calls, and malicious `.apk` applications requesting intrusive permissions.

**CyberShield – Community Cyber Safety & Awareness Platform** addresses this gap by combining structured multilingual learning (English, Hindi, Kannada), simulated scam detection challenges, a branching Digital Arrest call simulator, a rule-based malicious app permission analyzer, randomized/timed assessments with gated completion certificates, official emergency reporting guidance (1930 / `cybercrime.gov.in`), and an administrative pre-test/post-test analytics & campaign management dashboard.

### Problem Statement
Conventional awareness materials (static posters, pamphlets, one-way lectures) are passive. Citizens may read "do not click unknown links" yet still panic during an urgent KYC SMS threat or a coercive impersonation video call. CyberShield provides experiential, pressure-tested practice and measures real awareness gain between baseline Pre-Test and Post-Test assessments.

---

## 2. Objectives & Scope

### Primary Objectives
1. Educate communities on three high-impact threats: **Phishing & Online Fraud**, **Digital Arrest Scams**, and **Malicious Applications**.
2. Provide safe, interactive simulations using strictly fictional scenarios so learners practice under realistic social-engineering cues.
3. Measure learning impact objectively via Pre-Test vs Post-Test score tracking (`percentage_point_increase` and `relative_improvement_pct`).
4. Lower literacy and language barriers through **English, Hindi, and Kannada** support, large-text/high-contrast modes, and voice narration.
5. Guide affected citizens immediately to official reporting channels (**1930** helpline and `https://cybercrime.gov.in/`).

### Ethical & Technical Scope Boundaries
- Does **not** collect real OTPs, UPI PINs, bank credentials, or Aadhaar numbers.
- Does **not** distribute or execute real malware/APK binaries.
- Does **not** claim guaranteed malware detection from filenames/permissions alone.
- Does **not** file police reports itself; directs users to official portals.

---

## 3. Literature Survey & Existing System Comparison

| Aspect | Traditional Pamphlets / Static Portals | Generic MCQ Quiz Sites | CyberShield (Proposed Platform) |
|---|---|---|---|
| Learning Style | Passive reading | Isolated trivia | 6 interactive modules + checklists + mini-quizzes |
| Pressure Practice | None | None | Branching Digital Arrest call simulator + Scam Challenge |
| App Safety Education | Text warnings only | Rare | Rule-based App Permission & Category Mismatch inspector |
| Impact Measurement | No baseline tracking | Single score only | Pre-Test vs Post-Test delta + category error analytics |
| Accessibility | Often English-only text | Limited | EN / HI / KN + Large Text + High Contrast + Voice Reader |
| Outreach Tooling | Manual attendance sheets | None | Campaign QR PNG generator + CSV attendance reports |

---

## 4. Proposed System & Advantages

1. **Experiential Learning**: Learners actively classify deceptive SMS/WhatsApp/UPI prompts and navigate a multi-stage Digital Arrest call.
2. **Measurable Community Impact**: Built-in baseline Pre-Test and Post-Test assessments feed an Admin Analytics dashboard computing both percentage-point gains and relative improvement.
3. **Privacy-Preserving Gamification**: Leaderboards display auto-generated or sanitized pseudonyms (`ShieldFox-4021`), protecting real identities.
4. **Offline-Resilient Low-Bandwidth Design**: Zero external CDN runtime dependencies; charts render via native HTML5 Canvas and vector illustrations via inline SVGs.

---

## 5. Software & Hardware Requirements

### Software Requirements
- **Operating System**: Windows 10/11, Linux, or macOS
- **Runtime**: Python 3.11+ (verified on Python 3.13.16)
- **Web Framework**: Flask 3.1.3 (`Werkzeug`, `Jinja2`)
- **QR Generation**: `qrcode 8.2` + `Pillow 13.0.0`
- **Database**: SQLite 3 (default local runtime) or MySQL 8.0+ (`database/schema_mysql.sql`)
- **Testing**: `pytest 9.2.0`
- **Browser**: Any modern mobile or desktop browser (Chrome, Edge, Firefox, Safari)

### Hardware Requirements
- **Development / Local Demo Server**: Dual-core CPU, 4 GB RAM, 200 MB disk space
- **Client Device**: Any entry-level Android/iOS smartphone or desktop browser

---

## 6. System Architecture Diagram

```mermaid
flowchart TD
    User["Citizen / Learner Browser<br/>(Mobile & Desktop, EN/HI/KN + Voice)"] -->|"HTTPS / HTTP + CSRF"| FlaskApp["Flask Application Layer<br/>(cybershield/routes.py)"]
    Admin["Community Coordinator / Admin"] -->|"RBAC Authenticated Session"| FlaskApp

    subgraph Core["Application Services"]
        Auth["Auth & Security<br/>(Scrypt/PBKDF2 Hash, CSRF, RBAC)"]
        Modules["Learning Modules & Scam Challenge"]
        Sim["Digital Arrest Branching Engine"]
        AppCheck["Rule-Based App Permission Analyzer"]
        Quiz["Randomized/Timed Quiz & Certificate Gate"]
        Analytics["Pre/Post Impact & Campaign QR/CSV"]
        FAQ["Verified Cyber Safety FAQ Assistant"]
    end

    FlaskApp --> Core
    Core --> DB[("SQLite / MySQL Database<br/>12 Relational Tables")]
    FlaskApp -->|"External Official Guidance Links"| Official["1930 Helpline & cybercrime.gov.in"]
```

---

## 7. Use-Case Diagram

```mermaid
flowchart LR
    Guest["Visitor / Community Member"]
    Learner["Registered Learner"]
    Admin["Community Coordinator (Admin)"]

    Guest --> UC1(["Select Language EN/HI/KN & Accessibility"])
    Guest --> UC2(["Take Scam Challenge / Digital Arrest Sim"])
    Guest --> UC3(["Inspect Fictional App Permissions"])
    Guest --> UC4(["View 1930 Emergency Guide & Ask FAQ"])
    Guest --> UC5(["Register / Sign In"])

    Learner --> UC6(["Take Baseline Pre-Test"])
    Learner --> UC7(["Complete 6 Modules & Checklists"])
    Learner --> UC8(["Pass Post-Test & Unlock Certificate"])
    Learner --> UC9(["Earn Badges & View Pseudonym Leaderboard"])
    Learner --> UC10(["Submit Community Feedback"])

    Admin --> UC11(["View Pre/Post Analytics & Weak Categories"])
    Admin --> UC12(["Create Campaigns & Generate QR PNG"])
    Admin --> UC13(["Record Attendance & Export CSV"])
```

---

## 8. Data Flow Diagrams (DFD Level 0 & Level 1)

### DFD Level 0 (Context Diagram)
```mermaid
flowchart LR
    Learner((Learner)) -->|"Quiz Answers, Sim Choices, App Profile, Feedback"| CS["0.0 CyberShield Platform"]
    CS -->|"Modules, Red Flags, Risk Score, Certificate, 1930 Guide"| Learner
    Admin((Admin)) -->|"Campaign Details, Attendance"| CS
    CS -->|"Impact Analytics, QR Codes, CSV Reports"| Admin
```

### DFD Level 1
```mermaid
flowchart TD
    Learner((Learner)) -->|"1. Auth Request"| P1["1.0 Auth & Session Manager"]
    P1 <-->|"User Credentials / Hash"| D1[("D1: Users")]

    Learner -->|"2. Module Check / Quiz Answers"| P2["2.0 Learning & Quiz Engine"]
    P2 <-->|"Modules & Questions"| D2[("D2: Modules & Questions")]
    P2 -->|"Attempt Scores & Topic Breakdown"| D3[("D3: Quiz Attempts & Progress")]

    Learner -->|"3. Call Choices / App Profile"| P3["3.0 Simulators & Rule Checker"]
    P3 -->|"Decision Score & Status"| D4[("D4: Simulation Results")]

    P2 -->|"Eligibility Check"| P4["4.0 Certificate & Badge Issuer"]
    D3 --> P4
    D4 --> P4
    P4 -->|"Issued Cert ID"| D5[("D5: Certificates & Badges")]

    Admin((Admin)) -->|"5. Create Campaign / Request Stats"| P5["5.0 Analytics & Campaign Manager"]
    D3 --> P5
    P5 <-->|"Campaigns & Attendance"| D6[("D6: Campaigns & Feedback")]
```

---

## 9. ER Diagram & Database Schema

```mermaid
erDiagram
    USERS ||--o{ MODULE_PROGRESS : tracks
    MODULES ||--o{ MODULE_PROGRESS : has
    MODULES ||--o{ QUESTIONS : contains
    USERS ||--o{ QUIZ_ATTEMPTS : submits
    CAMPAIGNS ||--o{ QUIZ_ATTEMPTS : contextualizes
    USERS ||--o{ SIMULATION_RESULTS : records
    SIMULATIONS ||--o{ SIMULATION_RESULTS : generates
    USERS ||--o{ USER_BADGES : earns
    USERS ||--o| CERTIFICATES : unlocks
    CAMPAIGNS ||--o{ CAMPAIGN_PARTICIPANTS : logs
    USERS ||--o{ FEEDBACK : provides
    CAMPAIGNS ||--o{ FEEDBACK : collects
```

Full DDL scripts are maintained in:
- `database/schema_sqlite.sql` (active local runtime)
- `database/schema_mysql.sql` (MySQL 8+ production/college server DDL)

---

## 10. Module Descriptions

1. **`cybershield/config.py`**: Loads environment/persistent secret keys, session cookie hardening flags, and certificate eligibility thresholds.
2. **`cybershield/db.py`**: Manages SQLite connections (`PRAGMA foreign_keys = ON`), schema creation, and idempotent seeding of multilingual modules, 18 quiz questions, simulations, and default coordinator account.
3. **`cybershield/auth.py`**: Implements salted password hashing (`generate_password_hash`), constant-time CSRF validation (`hmac.compare_digest`), `@login_required` / `@admin_required` RBAC decorators, pseudonym generation, and sensitive-credential input checks.
4. **`cybershield/i18n.py`**: Stores English (`en`), Hindi (`hi`), and Kannada (`kn`) translations.
5. **`cybershield/seed_data.py`**: Stores all 6 learning modules (EN/HI/KN), 18 categorized multi-difficulty questions, 8 scam detection challenge cards, the branching Digital Arrest scenario tree, App Checker presets, and verified FAQ responses.
6. **`cybershield/engine.py`**: Implements rule-based app safety scoring (`analyze_app_safety`), quiz randomization and server-side grading (`prepare_quiz_questions`, `grade_quiz_submission`), pre/post impact computation (`compute_pre_post_impact`), gamification awards, strict certificate eligibility gating, and FAQ matching.
7. **`cybershield/routes.py`**: Exposes HTML views, JSON APIs, QR PNG streaming (`qrcode`), and CSV participation exports.

---

## 11. Testing Table & Verification Cases

All test cases are implemented and verified in `tests/`:

| Test ID | Area | Verification Case | Expected Result |
|---|---|---|---|
| TC-01 | Authentication & RBAC | Learner registration ignores forged `role=admin`; `/admin` denies learner | Status 403 for learner on `/admin` |
| TC-02 | CSRF & Password Hygiene | POST without valid CSRF token rejected; password stored as hash | Status 403 on missing CSRF; plaintext absent from DB |
| TC-03 | Learning Modules | Completing module requires checklist + correct mini-quiz answer | Progress saved in `module_progress` |
| TC-04 | Scam Challenge | Evaluating SMS/APK/Safe items returns `is_correct`, `red_flags`, `takeaway` | Accurate classification and explanations |
| TC-05 | Digital Arrest Simulator | Branching tree paths: immediate hangup (`100`), recovery (`80`), transfer (`10`) | Distinct scores and outcomes saved in `simulation_results` |
| TC-06 | Malicious App Checker | Flashlight requesting SMS + contacts triggers Category-Permission Mismatch + disclaimer | High risk classification (`>=55`) + disclaimer string |
| TC-07 | Quiz & Certificate Gate | Visiting `/certificate` without 6 modules + sim + >=70% post-test blocked; granted once complete | HTTP 403 before completion; unique `CS-YYYY-XXXXXX` after |
| TC-08 | Pre/Post Impact Math | `pre=40%`, `post=80%` -> `+40.0 pp`, `+100.0%` relative improvement; `pre=0` handled safely | Exact mathematical values returned |
| TC-09 | Multilingual & FAQ | Switching `/set-language/hi` and `/kn`; querying FAQ for APK / 1930 | Localized headings rendered; verified guidance returned |
| TC-10 | Admin Campaigns | Creating campaign returns code, PNG QR bytes (`\x89PNG`), attendance increment, and CSV export | HTTP 200 PNG and CSV attachment with attendee rows |
| TC-11 | Redirect & Payload Hardening | Protocol-relative `//evil` redirect blocked; non-dict JSON / invalid types return 400 | Redirect forced to `/`; 400 JSON errors instead of 500 |
| TC-12 | Quiz Replay & Timer | Cookie replay of `quiz_token` blocked; expired timed quiz denied badge/cert eligibility | Replay returns 400; `timed_out=True` blocks cert unlock |
| TC-13 | Compromised Sim Gate | Compromised Digital Arrest (`score=10`) does not unlock Certificate | `digital_arrest_completed=False`; `/certificate` 403 |
| TC-14 | CSV & Aadhaar Guards | Leading `=`/`+`/`@` neutralized in CSV; embedded 12-digit Aadhaar in feedback rejected | Prefixed `'` in CSV; 400 rejected on embedded digits |

---

## 12. Community Survey & Impact Evaluation Methodology

To demonstrate measurable community impact in your final submission:
1. Conduct a live session (college classroom, neighborhood, or senior-citizen group).
2. Create a Campaign in `/admin` and print/project its **QR Code** for attendees.
3. Have participants take the **Baseline Pre-Test** (`/quiz?mode=pre_test`).
4. Walk through the **6 Modules**, **Scam Challenge**, **Digital Arrest Simulator**, and **App Safety Checker**.
5. Have participants complete the **Final Post-Test** (`/quiz?mode=post_test`) and **Feedback** form (`/impact`).
6. Export the **CSV Participation Report** and record real computed metrics:

$$\text{Percentage-Point Increase} = \text{Post-test Avg} - \text{Pre-test Avg}$$

$$\text{Relative Improvement (\%)} = \frac{\text{Post-test Avg} - \text{Pre-test Avg}}{\text{Pre-test Avg}} \times 100$$

> **Integrity Rule:** Report only genuine scores gathered from real participants; never include illustrative or fabricated data as real results.

---

## 13. Security, Ethical Considerations & Limitations

- **Password & Session Security**: Salted password hashes, `HttpOnly` + `SameSite=Lax` cookies, CSRF tokens on every state-changing route, parameterized SQLite queries, and strict CSP (`script-src 'self'`).
- **Privacy by Design**: Public leaderboards and campaign CSV exports use pseudonyms/labels rather than exposing emails or sensitive personal IDs.
- **Limitations & Future Enhancements**:
  - The App Safety Checker is an educational rule engine; future versions can integrate static APK manifest inspection in an isolated sandbox or official threat feeds.
  - Voice explanations rely on browser Web Speech synthesis (`speechSynthesis`); adding pre-recorded regional MP3 audio packs would further help older devices without local TTS voices.
  - Multi-worker cloud deployment should set `CYBERSHIELD_DB_BACKEND=mysql` with MySQL 8+ and HTTPS (`CYBERSHIELD_HTTPS=1`).

---

## 14. Conclusion & References

### Conclusion
CyberShield transforms passive cyber-awareness material into an interactive, multilingual, measurable training platform covering India's most urgent citizen threats—phishing, digital arrest impersonation, and malicious mobile apps.

### Official References
1. National Cyber Crime Reporting Portal (MHA / I4C): https://cybercrime.gov.in/
2. National Cyber Crime Financial Fraud Helpline: **1930**
3. Indian Computer Emergency Response Team (CERT-In) Advisories: https://www.cert-in.org.in/
4. Press Information Bureau (PIB) Public Advisories on Digital Arrest Scams: https://pib.gov.in/
5. Reserve Bank of India (RBI) "RBI Kehta Hai" Cyber & UPI Safety Guidelines: https://www.rbi.org.in/
