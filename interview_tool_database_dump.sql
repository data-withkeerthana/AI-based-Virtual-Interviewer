-- MySQL 8.0.44 Compatible Database Dump
-- Host: localhost
-- Generation Time: November 09, 2024
-- Server version: 8.0.44
-- Database: interview_tool

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
SET AUTOCOMMIT = 0;
START TRANSACTION;
SET time_zone = "+00:00";
SET FOREIGN_KEY_CHECKS = 0;

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `interview_tool`
--

-- --------------------------------------------------------

--
-- Table structure for table `roles`
--

DROP TABLE IF EXISTS `roles`;
CREATE TABLE `roles` (
  `id` int NOT NULL AUTO_INCREMENT,
  `role_name` varchar(255) NOT NULL,
  `description` text,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  UNIQUE KEY `role_name` (`role_name`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `roles`
--

INSERT INTO `roles` (`id`, `role_name`, `description`, `created_at`) VALUES
(1, 'Frontend Developer', 'Develops user interfaces and client-side applications', '2025-08-03 17:26:28'),
(2, 'Backend Developer', 'Develops server-side logic and APIs', '2025-08-03 17:26:28'),
(3, 'Full Stack Developer', 'Works on both frontend and backend development', '2025-08-03 17:26:28'),
(4, 'Data Scientist', 'Analyzes data and builds predictive models', '2025-08-03 17:26:28'),
(5, 'Data Analyst', 'Interprets data and creates business reports and visualizations to support decision making', '2025-08-30 07:17:47'),
(6, 'DevOps Engineer', 'Manages infrastructure, deployment pipelines, and ensures reliable software delivery', '2025-08-30 07:17:47'),
(7, 'Mobile Developer', 'Creates mobile applications for iOS, Android, and cross-platform solutions', '2025-08-30 07:17:47'),
(8, 'QA Engineer', 'Tests software for quality assurance, creates test plans, and ensures product reliability', '2025-08-30 07:17:47'),
(9, 'Software Architect', 'Designs high-level software architecture and makes technical decisions for complex systems', '2025-08-30 07:17:47'),
(10, 'Machine Learning Engineer', 'Implements ML models in production, builds ML pipelines, and scales ML systems', '2025-08-30 07:17:47'),
(11, 'Cloud Engineer', 'Manages cloud infrastructure, implements cloud solutions, and ensures scalability', '2025-08-30 07:17:47'),
(12, 'Product Manager', 'Defines product strategy, requirements, and coordinates between technical and business teams', '2025-08-30 07:17:47'),
(13, 'Business Analyst', 'Analyzes business processes, requirements, and bridges gap between business and technical teams', '2025-08-30 07:17:47'),
(14, 'Cybersecurity Analyst', 'Protects systems from security threats, implements security measures, and monitors for vulnerabilities', '2025-08-30 07:17:47'),
(15, 'Database Administrator', 'Manages and maintains database systems, ensures performance and data integrity', '2025-08-30 07:17:47'),
(16, 'Financial Analyst', 'Analyzes financial data, creates models, and provides insights for investment and business decisions', '2025-08-31 22:33:19'),
(17, 'Sales Representative', 'Manages client relationships, drives revenue growth, and closes deals using consultative selling approaches', '2025-08-31 22:33:19');

-- --------------------------------------------------------

--
-- Table structure for table `questions`
--

DROP TABLE IF EXISTS `questions`;
CREATE TABLE `questions` (
  `id` int NOT NULL AUTO_INCREMENT,
  `role_id` int DEFAULT NULL,
  `difficulty` enum('easy','intermediate','advanced') NOT NULL,
  `question` text NOT NULL,
  `answer` text,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `role_id` (`role_id`),
  CONSTRAINT `questions_ibfk_1` FOREIGN KEY (`role_id`) REFERENCES `roles` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- --------------------------------------------------------

--
-- Table structure for table `users`
--

DROP TABLE IF EXISTS `users`;
CREATE TABLE `users` (
  `id` int NOT NULL AUTO_INCREMENT,
  `username` varchar(255) NOT NULL,
  `email` varchar(255) NOT NULL,
  `password` varchar(255) NOT NULL,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  UNIQUE KEY `username` (`username`),
  UNIQUE KEY `email` (`email`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- --------------------------------------------------------

--
-- Table structure for table `user_resumes`
--

DROP TABLE IF EXISTS `user_resumes`;
CREATE TABLE `user_resumes` (
  `id` int NOT NULL AUTO_INCREMENT,
  `user_id` int DEFAULT NULL,
  `filename` varchar(255) NOT NULL,
  `file_path` varchar(500) NOT NULL,
  `extracted_text` text,
  `skills` text,
  `experience_years` int DEFAULT NULL,
  `suggested_roles` text,
  `uploaded_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `user_id` (`user_id`),
  CONSTRAINT `user_resumes_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- AUTO_INCREMENT for dumped tables
--

ALTER TABLE `roles` AUTO_INCREMENT=18;
ALTER TABLE `questions` AUTO_INCREMENT=1;
ALTER TABLE `users` AUTO_INCREMENT=1;
ALTER TABLE `user_resumes` AUTO_INCREMENT=1;

SET FOREIGN_KEY_CHECKS = 1;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;