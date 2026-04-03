-- Additional tables for performance tracking and interview results

-- Update interview_sessions table to include more performance data
ALTER TABLE interview_sessions
ADD COLUMN duration_seconds INT DEFAULT NULL,
ADD COLUMN questions_answered INT DEFAULT 0,
ADD COLUMN overall_score DECIMAL(5,2) DEFAULT NULL,
ADD COLUMN technical_score DECIMAL(5,2) DEFAULT NULL,
ADD COLUMN behavioral_score DECIMAL(5,2) DEFAULT NULL,
ADD COLUMN communication_score DECIMAL(5,2) DEFAULT NULL,
ADD COLUMN content_accuracy_score DECIMAL(5,2) DEFAULT NULL,
ADD COLUMN overall_rating VARCHAR(50) DEFAULT NULL,
ADD COLUMN analysis_type VARCHAR(50) DEFAULT 'simplified_scoring',
ADD COLUMN performance_data JSON DEFAULT NULL;

-- Create interview_responses table to store individual question responses
CREATE TABLE IF NOT EXISTS interview_responses (
    id INT AUTO_INCREMENT PRIMARY KEY,
    session_id INT NOT NULL,
    question_id INT NOT NULL,
    response_text TEXT,
    response_audio_file VARCHAR(255),
    response_video_file VARCHAR(255),
    response_duration_seconds INT,
    accuracy_score DECIMAL(5,2),
    technical_accuracy DECIMAL(5,2),
    completeness_score DECIMAL(5,2),
    grammar_score DECIMAL(5,2),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (session_id) REFERENCES interview_sessions(id) ON DELETE CASCADE,
    FOREIGN KEY (question_id) REFERENCES questions(id) ON DELETE CASCADE,
    INDEX idx_session_responses (session_id),
    INDEX idx_question_responses (question_id)
);

-- Create performance_analytics table for aggregated statistics
CREATE TABLE IF NOT EXISTS performance_analytics (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    role_id INT NOT NULL,
    date_analyzed DATE NOT NULL,
    total_interviews INT DEFAULT 0,
    avg_overall_score DECIMAL(5,2) DEFAULT NULL,
    avg_technical_score DECIMAL(5,2) DEFAULT NULL,
    avg_behavioral_score DECIMAL(5,2) DEFAULT NULL,
    avg_communication_score DECIMAL(5,2) DEFAULT NULL,
    best_score DECIMAL(5,2) DEFAULT NULL,
    improvement_trend DECIMAL(5,2) DEFAULT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (role_id) REFERENCES roles(id) ON DELETE CASCADE,
    UNIQUE KEY unique_user_role_date (user_id, role_id, date_analyzed),
    INDEX idx_user_analytics (user_id),
    INDEX idx_role_analytics (role_id),
    INDEX idx_date_analytics (date_analyzed)
);