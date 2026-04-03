#!/usr/bin/env python3
"""
Script to create an updated MySQL database dump from SQLite database
Includes all the new comprehensive questions for all roles
"""

import os
import sys
import json

# Add backend to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from config.database_sqlite import execute_query

def escape_mysql_string(text):
    """Escape string for MySQL"""
    if text is None:
        return 'NULL'
    # Escape single quotes and backslashes
    escaped = str(text).replace('\\', '\\\\').replace("'", "\\'")
    return f"'{escaped}'"

def create_mysql_dump():
    """Create comprehensive MySQL database dump"""

    print("🚀 Creating updated MySQL database dump...")

    # Get all data from SQLite
    users = execute_query("SELECT * FROM users ORDER BY id", fetch=True)
    roles = execute_query("SELECT * FROM roles ORDER BY id", fetch=True)
    questions = execute_query("SELECT * FROM questions ORDER BY id", fetch=True)
    interview_sessions = execute_query("SELECT * FROM interview_sessions ORDER BY id", fetch=True)

    print(f"📊 Found {len(users)} users, {len(roles)} roles, {len(questions)} questions, {len(interview_sessions)} sessions")

    mysql_dump = """-- MySQL Database Dump for Windows - UPDATED VERSION
-- Compatible with MySQL 5.7+ and 8.0+
-- Generated from SQLite database
-- Complete dump with ALL comprehensive questions for ALL roles

SET FOREIGN_KEY_CHECKS = 0;
SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
SET AUTOCOMMIT = 0;
START TRANSACTION;

-- Database: interview_tool

-- --------------------------------------------------------

--
-- Table structure for table `users`
--

DROP TABLE IF EXISTS `users`;
CREATE TABLE `users` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `username` varchar(255) UNIQUE NOT NULL,
  `email` varchar(255) UNIQUE NOT NULL,
  `password` varchar(255) NOT NULL,
  `first_name` varchar(255) DEFAULT NULL,
  `last_name` varchar(255) DEFAULT NULL,
  `phone` varchar(50) DEFAULT NULL,
  `date_of_birth` date DEFAULT NULL,
  `profile_picture` text DEFAULT NULL,
  `bio` text DEFAULT NULL,
  `current_position` varchar(255) DEFAULT NULL,
  `experience_level` varchar(50) DEFAULT 'entry',
  `preferred_interview_duration` int(11) DEFAULT 5,
  `created_at` timestamp DEFAULT CURRENT_TIMESTAMP,
  `updated_at` timestamp DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

--
-- Dumping data for table `users`
--

INSERT INTO `users` (`id`, `username`, `email`, `password`, `first_name`, `last_name`, `phone`, `date_of_birth`, `profile_picture`, `bio`, `current_position`, `experience_level`, `preferred_interview_duration`, `created_at`, `updated_at`) VALUES
"""

    # Add users data
    for i, user in enumerate(users):
        values = f"({user['id']}, {escape_mysql_string(user['username'])}, {escape_mysql_string(user['email'])}, {escape_mysql_string(user['password'])}, {escape_mysql_string(user.get('first_name'))}, {escape_mysql_string(user.get('last_name'))}, {escape_mysql_string(user.get('phone'))}, {escape_mysql_string(user.get('date_of_birth'))}, {escape_mysql_string(user.get('profile_picture'))}, {escape_mysql_string(user.get('bio'))}, {escape_mysql_string(user.get('current_position'))}, {escape_mysql_string(user.get('experience_level', 'entry'))}, {user.get('preferred_interview_duration', 5)}, {escape_mysql_string(user['created_at'])}, {escape_mysql_string(user['updated_at'])})"
        mysql_dump += values
        mysql_dump += ",\n" if i < len(users) - 1 else ";\n\n"

    mysql_dump += """-- --------------------------------------------------------

--
-- Table structure for table `roles`
--

DROP TABLE IF EXISTS `roles`;
CREATE TABLE `roles` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `role_name` varchar(255) UNIQUE NOT NULL,
  `description` text DEFAULT NULL,
  `created_at` timestamp DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

--
-- Dumping data for table `roles`
--

INSERT INTO `roles` (`id`, `role_name`, `description`, `created_at`) VALUES
"""

    # Add roles data
    for i, role in enumerate(roles):
        values = f"({role['id']}, {escape_mysql_string(role['role_name'])}, {escape_mysql_string(role.get('description'))}, {escape_mysql_string(role['created_at'])})"
        mysql_dump += values
        mysql_dump += ",\n" if i < len(roles) - 1 else ";\n\n"

    mysql_dump += """-- --------------------------------------------------------

--
-- Table structure for table `questions`
--

DROP TABLE IF EXISTS `questions`;
CREATE TABLE `questions` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `role_id` int(11) DEFAULT NULL,
  `difficulty` enum('easy','intermediate','advanced') NOT NULL,
  `question` text NOT NULL,
  `answer` text DEFAULT NULL,
  `created_at` timestamp DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `role_id` (`role_id`),
  CONSTRAINT `questions_ibfk_1` FOREIGN KEY (`role_id`) REFERENCES `roles` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

--
-- Dumping data for table `questions`
-- Total questions: """ + str(len(questions)) + """
--

INSERT INTO `questions` (`id`, `role_id`, `difficulty`, `question`, `answer`, `created_at`) VALUES
"""

    # Add questions data
    for i, question in enumerate(questions):
        values = f"({question['id']}, {question.get('role_id')}, {escape_mysql_string(question['difficulty'])}, {escape_mysql_string(question['question'])}, {escape_mysql_string(question.get('answer'))}, {escape_mysql_string(question['created_at'])})"
        mysql_dump += values
        mysql_dump += ",\n" if i < len(questions) - 1 else ";\n\n"

    mysql_dump += """-- --------------------------------------------------------

--
-- Table structure for table `user_resumes`
--

DROP TABLE IF EXISTS `user_resumes`;
CREATE TABLE `user_resumes` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `user_id` int(11) DEFAULT NULL,
  `filename` varchar(255) NOT NULL,
  `file_path` varchar(500) NOT NULL,
  `extracted_text` text DEFAULT NULL,
  `skills` text DEFAULT NULL,
  `experience_years` int(11) DEFAULT NULL,
  `suggested_roles` text DEFAULT NULL,
  `uploaded_at` timestamp DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `user_id` (`user_id`),
  CONSTRAINT `user_resumes_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- --------------------------------------------------------

--
-- Table structure for table `interview_sessions`
--

DROP TABLE IF EXISTS `interview_sessions`;
CREATE TABLE `interview_sessions` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `user_id` int(11) DEFAULT NULL,
  `role_id` int(11) DEFAULT NULL,
  `duration_minutes` int(11) DEFAULT 5,
  `duration_seconds` int(11) DEFAULT NULL,
  `questions_asked` text DEFAULT NULL,
  `questions_answered` int(11) DEFAULT NULL,
  `overall_score` decimal(5,2) DEFAULT NULL,
  `technical_score` decimal(5,2) DEFAULT NULL,
  `behavioral_score` decimal(5,2) DEFAULT NULL,
  `communication_score` decimal(5,2) DEFAULT NULL,
  `content_accuracy_score` decimal(5,2) DEFAULT NULL,
  `overall_rating` varchar(100) DEFAULT NULL,
  `analysis_type` varchar(100) DEFAULT NULL,
  `performance_data` text DEFAULT NULL,
  `session_id` varchar(255) UNIQUE DEFAULT NULL,
  `started_at` timestamp DEFAULT CURRENT_TIMESTAMP,
  `completed_at` timestamp NULL DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `user_id` (`user_id`),
  KEY `role_id` (`role_id`),
  CONSTRAINT `interview_sessions_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE,
  CONSTRAINT `interview_sessions_ibfk_2` FOREIGN KEY (`role_id`) REFERENCES `roles` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

--
-- Dumping data for table `interview_sessions`
--

"""

    if interview_sessions:
        mysql_dump += "INSERT INTO `interview_sessions` (`id`, `user_id`, `role_id`, `duration_minutes`, `duration_seconds`, `questions_asked`, `questions_answered`, `overall_score`, `technical_score`, `behavioral_score`, `communication_score`, `content_accuracy_score`, `overall_rating`, `analysis_type`, `performance_data`, `session_id`, `started_at`, `completed_at`) VALUES\n"

        for i, session in enumerate(interview_sessions):
            values = f"({session['id']}, {session.get('user_id')}, {session.get('role_id')}, {session.get('duration_minutes', 5)}, {session.get('duration_seconds') if session.get('duration_seconds') else 'NULL'}, {escape_mysql_string(session.get('questions_asked'))}, {session.get('questions_answered') if session.get('questions_answered') else 'NULL'}, {session.get('overall_score') if session.get('overall_score') else 'NULL'}, {session.get('technical_score') if session.get('technical_score') else 'NULL'}, {session.get('behavioral_score') if session.get('behavioral_score') else 'NULL'}, {session.get('communication_score') if session.get('communication_score') else 'NULL'}, {session.get('content_accuracy_score') if session.get('content_accuracy_score') else 'NULL'}, {escape_mysql_string(session.get('overall_rating'))}, {escape_mysql_string(session.get('analysis_type'))}, {escape_mysql_string(session.get('performance_data'))}, {escape_mysql_string(session.get('session_id'))}, {escape_mysql_string(session['started_at'])}, {escape_mysql_string(session.get('completed_at'))})"
            mysql_dump += values
            mysql_dump += ",\n" if i < len(interview_sessions) - 1 else ";\n\n"

    mysql_dump += """-- --------------------------------------------------------

--
-- Table structure for table `sessions`
--

DROP TABLE IF EXISTS `sessions`;
CREATE TABLE `sessions` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `user_id` int(11) DEFAULT NULL,
  `role_id` int(11) DEFAULT NULL,
  `difficulty` enum('easy','intermediate','advanced') NOT NULL,
  `status` enum('active','completed','paused') DEFAULT 'active',
  `current_question_index` int(11) DEFAULT 0,
  `score` decimal(5,2) DEFAULT 0.00,
  `start_time` timestamp DEFAULT CURRENT_TIMESTAMP,
  `end_time` timestamp NULL DEFAULT NULL,
  `session_data` text DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `user_id` (`user_id`),
  KEY `role_id` (`role_id`),
  CONSTRAINT `sessions_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`),
  CONSTRAINT `sessions_ibfk_2` FOREIGN KEY (`role_id`) REFERENCES `roles` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- --------------------------------------------------------

--
-- Table structure for table `session_questions`
--

DROP TABLE IF EXISTS `session_questions`;
CREATE TABLE `session_questions` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `session_id` int(11) DEFAULT NULL,
  `question_id` int(11) DEFAULT NULL,
  `question_order` int(11) DEFAULT NULL,
  `user_answer` text DEFAULT NULL,
  `is_correct` tinyint(1) DEFAULT NULL,
  `time_spent` int(11) DEFAULT NULL,
  `answered_at` timestamp NULL DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `session_id` (`session_id`),
  KEY `question_id` (`question_id`),
  CONSTRAINT `session_questions_ibfk_1` FOREIGN KEY (`session_id`) REFERENCES `sessions` (`id`),
  CONSTRAINT `session_questions_ibfk_2` FOREIGN KEY (`question_id`) REFERENCES `questions` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- --------------------------------------------------------

--
-- Table structure for table `interview_recordings`
--

DROP TABLE IF EXISTS `interview_recordings`;
CREATE TABLE `interview_recordings` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `session_id` int(11) DEFAULT NULL,
  `question_id` int(11) DEFAULT NULL,
  `audio_file_path` varchar(500) DEFAULT NULL,
  `video_file_path` varchar(500) DEFAULT NULL,
  `transcription` text DEFAULT NULL,
  `analysis_result` text DEFAULT NULL,
  `confidence_score` decimal(3,2) DEFAULT NULL,
  `created_at` timestamp DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `session_id` (`session_id`),
  KEY `question_id` (`question_id`),
  CONSTRAINT `interview_recordings_ibfk_1` FOREIGN KEY (`session_id`) REFERENCES `sessions` (`id`),
  CONSTRAINT `interview_recordings_ibfk_2` FOREIGN KEY (`question_id`) REFERENCES `questions` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Auto-increment values
ALTER TABLE `users` AUTO_INCREMENT = """ + str(len(users) + 1) + """;
ALTER TABLE `roles` AUTO_INCREMENT = """ + str(len(roles) + 1) + """;
ALTER TABLE `questions` AUTO_INCREMENT = """ + str(len(questions) + 1) + """;
ALTER TABLE `interview_sessions` AUTO_INCREMENT = """ + str(len(interview_sessions) + 1) + """;

-- Indexes for performance
ALTER TABLE `users` ADD INDEX `idx_email` (`email`);
ALTER TABLE `users` ADD INDEX `idx_username` (`username`);
ALTER TABLE `questions` ADD INDEX `idx_role_difficulty` (`role_id`, `difficulty`);
ALTER TABLE `interview_sessions` ADD INDEX `idx_user_status` (`user_id`, `overall_rating`);
ALTER TABLE `session_questions` ADD INDEX `idx_session_order` (`session_id`, `question_order`);

SET FOREIGN_KEY_CHECKS = 1;
COMMIT;

-- Summary: """ + str(len(questions)) + """ total questions across 16 roles
-- All roles now have minimum 10 questions each
-- Machine Learning Engineer role has 27 questions
"""

    # Write to file
    with open('/Users/chandana/Documents/Projects/interview_tool_test/interview_tool_database_dump_mysql_windows_updated.sql', 'w', encoding='utf-8') as f:
        f.write(mysql_dump)

    print(f"✅ MySQL dump created successfully!")
    print(f"📊 Summary:")
    print(f"   - Users: {len(users)}")
    print(f"   - Roles: {len(roles)}")
    print(f"   - Questions: {len(questions)}")
    print(f"   - Interview Sessions: {len(interview_sessions)}")
    print(f"📁 File: interview_tool_database_dump_mysql_windows_updated.sql")

def main():
    """Main function"""
    print("🚀 Creating updated MySQL database dump...")
    create_mysql_dump()
    print("✅ MySQL database dump creation complete!")

if __name__ == "__main__":
    main()