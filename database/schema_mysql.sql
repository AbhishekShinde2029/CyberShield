-- CyberShield MySQL 8+ Production / College Deployment Schema
-- Create database: CREATE DATABASE IF NOT EXISTS cybershield CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
-- USE cybershield;

CREATE TABLE IF NOT EXISTS users (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(120) NOT NULL,
    pseudonym VARCHAR(64) NOT NULL UNIQUE,
    email VARCHAR(190) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    role ENUM('learner', 'admin') NOT NULL DEFAULT 'learner',
    preferred_language ENUM('en', 'hi', 'kn') NOT NULL DEFAULT 'en',
    points INT NOT NULL DEFAULT 0,
    streak_days INT NOT NULL DEFAULT 1,
    last_active_date DATE NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS modules (
    module_id INT AUTO_INCREMENT PRIMARY KEY,
    slug VARCHAR(80) NOT NULL UNIQUE,
    category VARCHAR(60) NOT NULL,
    display_order INT NOT NULL,
    title_en VARCHAR(200) NOT NULL,
    title_hi VARCHAR(200) NOT NULL,
    title_kn VARCHAR(200) NOT NULL,
    summary_en TEXT NOT NULL,
    summary_hi TEXT NOT NULL,
    summary_kn TEXT NOT NULL,
    content_json JSON NOT NULL
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS module_progress (
    progress_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    module_id INT NOT NULL,
    checklist_completed TINYINT(1) NOT NULL DEFAULT 0,
    mini_quiz_passed TINYINT(1) NOT NULL DEFAULT 0,
    completed_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    UNIQUE KEY uq_user_module (user_id, module_id),
    CONSTRAINT fk_mp_user FOREIGN KEY (user_id) REFERENCES users (user_id) ON DELETE CASCADE,
    CONSTRAINT fk_mp_module FOREIGN KEY (module_id) REFERENCES modules (module_id) ON DELETE CASCADE
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS questions (
    question_id INT AUTO_INCREMENT PRIMARY KEY,
    module_id INT NOT NULL,
    category VARCHAR(60) NOT NULL,
    difficulty ENUM('beginner', 'intermediate', 'advanced') NOT NULL DEFAULT 'beginner',
    question_en TEXT NOT NULL,
    question_hi TEXT NOT NULL,
    question_kn TEXT NOT NULL,
    options_json JSON NOT NULL,
    correct_option ENUM('A', 'B', 'C', 'D') NOT NULL,
    explanation_en TEXT NOT NULL,
    explanation_hi TEXT NOT NULL,
    explanation_kn TEXT NOT NULL,
    CONSTRAINT fk_q_module FOREIGN KEY (module_id) REFERENCES modules (module_id) ON DELETE CASCADE
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS campaigns (
    campaign_id INT AUTO_INCREMENT PRIMARY KEY,
    campaign_code VARCHAR(40) NOT NULL UNIQUE,
    campaign_name VARCHAR(180) NOT NULL,
    location VARCHAR(180) NOT NULL,
    event_date DATE NOT NULL,
    target_module VARCHAR(80) NOT NULL DEFAULT 'all',
    expected_participants INT NOT NULL DEFAULT 30,
    recorded_attendance INT NOT NULL DEFAULT 0,
    notes TEXT,
    created_by INT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_camp_creator FOREIGN KEY (created_by) REFERENCES users (user_id) ON DELETE SET NULL
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS quiz_attempts (
    attempt_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NULL,
    campaign_id INT NULL,
    quiz_type ENUM('pre_test', 'post_test', 'practice', 'timed') NOT NULL,
    difficulty VARCHAR(20) NOT NULL DEFAULT 'all',
    score INT NOT NULL,
    total_questions INT NOT NULL,
    percentage DECIMAL(5,2) NOT NULL,
    duration_seconds INT NOT NULL DEFAULT 0,
    qualifies_for_cert TINYINT(1) NOT NULL DEFAULT 0,
    topic_breakdown_json JSON NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_qa_user_type (user_id, quiz_type),
    CONSTRAINT fk_qa_user FOREIGN KEY (user_id) REFERENCES users (user_id) ON DELETE SET NULL,
    CONSTRAINT fk_qa_campaign FOREIGN KEY (campaign_id) REFERENCES campaigns (campaign_id) ON DELETE SET NULL
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS simulations (
    simulation_id INT AUTO_INCREMENT PRIMARY KEY,
    slug VARCHAR(80) NOT NULL UNIQUE,
    title VARCHAR(180) NOT NULL,
    threat_category ENUM('phishing', 'digital_arrest', 'malicious_apps') NOT NULL,
    scenario_json JSON NOT NULL
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS simulation_results (
    result_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NULL,
    simulation_id INT NOT NULL,
    decision_score INT NOT NULL,
    completion_status VARCHAR(60) NOT NULL,
    details_json JSON NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_sr_user (user_id, simulation_id),
    CONSTRAINT fk_sr_user FOREIGN KEY (user_id) REFERENCES users (user_id) ON DELETE SET NULL,
    CONSTRAINT fk_sr_sim FOREIGN KEY (simulation_id) REFERENCES simulations (simulation_id) ON DELETE CASCADE
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS campaign_participants (
    participant_id INT AUTO_INCREMENT PRIMARY KEY,
    campaign_id INT NOT NULL,
    user_id INT NULL,
    attendee_label VARCHAR(80) NOT NULL,
    pre_score DECIMAL(5,2) NULL,
    post_score DECIMAL(5,2) NULL,
    checked_in_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_cp_campaign FOREIGN KEY (campaign_id) REFERENCES campaigns (campaign_id) ON DELETE CASCADE,
    CONSTRAINT fk_cp_user FOREIGN KEY (user_id) REFERENCES users (user_id) ON DELETE SET NULL
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS feedback (
    feedback_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NULL,
    campaign_id INT NULL,
    rating TINYINT NOT NULL,
    confidence_after TINYINT NOT NULL DEFAULT 4,
    comments TEXT NOT NULL,
    submitted_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_fb_user FOREIGN KEY (user_id) REFERENCES users (user_id) ON DELETE SET NULL,
    CONSTRAINT fk_fb_campaign FOREIGN KEY (campaign_id) REFERENCES campaigns (campaign_id) ON DELETE SET NULL
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS user_badges (
    badge_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    badge_code VARCHAR(60) NOT NULL,
    badge_name VARCHAR(120) NOT NULL,
    awarded_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    UNIQUE KEY uq_user_badge (user_id, badge_code),
    CONSTRAINT fk_ub_user FOREIGN KEY (user_id) REFERENCES users (user_id) ON DELETE CASCADE
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS certificates (
    certificate_id VARCHAR(32) PRIMARY KEY,
    user_id INT NOT NULL UNIQUE,
    recipient_name VARCHAR(120) NOT NULL,
    final_score DECIMAL(5,2) NOT NULL,
    issued_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_cert_user FOREIGN KEY (user_id) REFERENCES users (user_id) ON DELETE CASCADE
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS used_quiz_tokens (
    token VARCHAR(64) PRIMARY KEY,
    used_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS password_reset_tokens (
    token_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    token_hash CHAR(64) NOT NULL UNIQUE,
    expires_at DATETIME NOT NULL,
    used TINYINT(1) NOT NULL DEFAULT 0,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_prt_user FOREIGN KEY (user_id) REFERENCES users (user_id) ON DELETE CASCADE
) ENGINE=InnoDB;
