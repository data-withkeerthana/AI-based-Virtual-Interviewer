-- Create interview_tool database schema

CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    email TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    first_name TEXT,
    last_name TEXT,
    phone TEXT,
    date_of_birth DATE,
    profile_picture TEXT,
    bio TEXT,
    current_position TEXT,
    experience_level TEXT DEFAULT 'entry',
    preferred_interview_duration INTEGER DEFAULT 5,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE roles (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    role_name TEXT UNIQUE NOT NULL,
    description TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE questions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    role_id INTEGER,
    difficulty TEXT CHECK(difficulty IN ('easy','intermediate','advanced')) NOT NULL,
    question TEXT NOT NULL,
    answer TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (role_id) REFERENCES roles(id) ON DELETE CASCADE
);

CREATE TABLE user_resumes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    filename TEXT NOT NULL,
    file_path TEXT NOT NULL,
    extracted_text TEXT,
    skills TEXT,
    experience_years INTEGER,
    suggested_roles TEXT,
    uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

CREATE TABLE interview_sessions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    role_id INTEGER,
    duration_minutes INTEGER DEFAULT 5,
    duration_seconds INTEGER,
    questions_asked TEXT,
    questions_answered INTEGER,
    overall_score REAL,
    technical_score REAL,
    behavioral_score REAL,
    communication_score REAL,
    content_accuracy_score REAL,
    overall_rating TEXT,
    analysis_type TEXT,
    performance_data TEXT,
    session_id TEXT UNIQUE,
    started_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    completed_at TIMESTAMP NULL,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (role_id) REFERENCES roles(id) ON DELETE CASCADE
);

-- Insert default user
INSERT INTO users (username, email, password, created_at)
VALUES ('Chandana', 'chandana@example.com',
        'pbkdf2:sha256:600000$xfhyKUIem7Sd1B64$aede939a8bc6179f8a02aa88eb47a1e22cb7ea9180619e68429a25727572f1d7',
        '2025-08-29 00:15:42');