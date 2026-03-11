-- ── Users table ──────────────────────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS users (
    user_id       SERIAL PRIMARY KEY,
    full_name     VARCHAR(150) NOT NULL,
    phone_number  VARCHAR(10) UNIQUE NOT NULL,
    password_hash TEXT,
    created_at    TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CHECK (phone_number ~ '^[0-9]{10}$')
);

-- ── Conversations table ───────────────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS conversations (
    conversation_id SERIAL PRIMARY KEY,
    user_id         INT,
    started_at      TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    ended_at        TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
);

-- ── Messages table ────────────────────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS messages (
    message_id      SERIAL PRIMARY KEY,
    conversation_id INT NOT NULL,
    sender_role     VARCHAR(20) NOT NULL,
    message_text    TEXT NOT NULL,
    image_url       TEXT,
    image_type      VARCHAR(50),
    created_at      TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (conversation_id) REFERENCES conversations(conversation_id) ON DELETE CASCADE,
    CHECK (sender_role IN ('user','assistant','system'))
);

-- ── Triage logs table ─────────────────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS triage_logs (
    triage_id       SERIAL PRIMARY KEY,
    conversation_id INT,
    risk_level      VARCHAR(20),
    ai_summary      TEXT,
    created_at      TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (conversation_id) REFERENCES conversations(conversation_id) ON DELETE CASCADE
);

-- ── Migration: add new columns to existing tables (safe to run on existing DB) ─
ALTER TABLE users ADD COLUMN IF NOT EXISTS password_hash TEXT;
ALTER TABLE messages ADD COLUMN IF NOT EXISTS image_url TEXT;
ALTER TABLE messages ADD COLUMN IF NOT EXISTS image_type VARCHAR(50);