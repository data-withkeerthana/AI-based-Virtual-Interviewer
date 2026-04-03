-- MySQL Database Dump for Windows
-- Compatible with MySQL 5.7+ and 8.0+
-- Generated from SQLite database
-- Complete dump with all tables and data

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
(1, 'Chandana', 'chandana@example.com', 'pbkdf2:sha256:600000$xfhyKUIem7Sd1B64$aede939a8bc6179f8a02aa88eb47a1e22cb7ea9180619e68429a25727572f1d7', NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'entry', 5, '2025-08-29 00:15:42', '2025-11-09 22:35:18'),
(2, 'chundu1', 'chandu1@gmail.com', 'pbkdf2:sha256:600000$nT9pfAmFyWZFGJDV$8fb2cdaf768faefb515d8c063f288a6c69b6efacfe8c324dfe091c0ebc908d93', NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'entry', 5, '2025-11-09 22:40:28', '2025-11-09 22:40:28');

-- --------------------------------------------------------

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
(1, 'Frontend Developer', 'Develops user interfaces and client-side applications', '2025-11-11 14:54:24'),
(2, 'Backend Developer', 'Develops server-side logic and APIs', '2025-11-11 14:54:24'),
(3, 'Full Stack Developer', 'Works on both frontend and backend development', '2025-11-11 14:54:24'),
(4, 'Data Scientist', 'Analyzes data and builds predictive models', '2025-11-11 14:54:24'),
(5, 'DevOps Engineer', 'Manages infrastructure, deployment pipelines, and ensures reliable software delivery', '2025-11-11 14:54:24'),
(6, 'Mobile Developer', 'Creates mobile applications for iOS, Android, and cross-platform solutions', '2025-11-11 14:54:24'),
(7, 'QA Engineer', 'Tests software for quality assurance, creates test plans, and ensures product reliability', '2025-11-11 14:54:24'),
(8, 'Software Architect', 'Designs high-level software architecture and makes technical decisions for complex systems', '2025-11-11 14:54:24'),
(9, 'Machine Learning Engineer', 'Implements ML models in production, builds ML pipelines, and scales ML systems', '2025-11-11 14:54:24'),
(10, 'Cloud Engineer', 'Manages cloud infrastructure, implements cloud solutions, and ensures scalability', '2025-11-11 14:54:24'),
(11, 'Product Manager', 'Defines product strategy, requirements, and coordinates between technical and business teams', '2025-11-11 14:54:24'),
(12, 'Business Analyst', 'Analyzes business processes, requirements, and bridges gap between business and technical teams', '2025-11-11 14:54:24'),
(13, 'Cybersecurity Analyst', 'Protects systems from security threats, implements security measures, and monitors for vulnerabilities', '2025-11-11 14:54:24'),
(14, 'Database Administrator', 'Manages and maintains database systems, ensures performance and data integrity', '2025-11-11 14:54:24'),
(15, 'Financial Analyst', 'Analyzes financial data, creates models, and provides insights for investment and business decisions', '2025-11-11 14:54:24'),
(16, 'Sales Representative', 'Manages client relationships, drives revenue growth, and closes deals using consultative selling approaches', '2025-11-11 14:54:24');

-- --------------------------------------------------------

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
--

INSERT INTO `questions` (`id`, `role_id`, `difficulty`, `question`, `answer`, `created_at`) VALUES
(1, 2, 'intermediate', 'What is the difference between SQL and NoSQL databases?', 'SQL databases are relational, use structured schemas, and support ACID transactions. NoSQL databases are non-relational, have flexible schemas, and are designed for horizontal scaling.', '2025-11-11 14:54:24'),
(2, 2, 'intermediate', 'Explain the concept of database indexing and its impact on performance.', 'Database indexing creates data structures that improve query performance by providing faster data retrieval paths. Indexes speed up SELECT operations but slow down INSERT, UPDATE, and DELETE operations.', '2025-11-11 14:54:24'),
(3, 2, 'advanced', 'What are RESTful APIs and what are the key principles?', 'REST is an architectural style for web services. Key principles include: stateless communication, uniform interface using HTTP methods, resource-based URLs, representation through JSON/XML.', '2025-11-11 14:54:24'),
(4, 1, 'easy', 'What is the difference between HTML, CSS, and JavaScript?', 'HTML provides structure, CSS handles styling and layout, JavaScript adds interactivity and dynamic behavior to web pages.', '2025-11-11 14:54:24'),
(5, 1, 'intermediate', 'Explain the concept of responsive web design.', 'Responsive web design ensures websites work well on various devices and screen sizes using flexible layouts, media queries, and fluid grids.', '2025-11-11 14:54:24'),
(6, 1, 'advanced', 'What is the Virtual DOM and how does it improve performance?', 'Virtual DOM is a JavaScript representation of the actual DOM. It allows frameworks like React to efficiently update only changed elements instead of re-rendering the entire page.', '2025-11-11 14:54:24'),
(7, 3, 'intermediate', 'How do you handle state management in a full-stack application?', 'State can be managed using frontend stores (Redux, Zustand), backend sessions, databases, and caching layers. Choose based on data scope and persistence needs.', '2025-11-11 14:54:24'),
(8, 3, 'advanced', 'Explain the process of deploying a full-stack application.', 'Deployment involves building the frontend, configuring the backend server, setting up databases, configuring reverse proxy, SSL certificates, and monitoring.', '2025-11-11 14:54:24'),
(9, 4, 'easy', 'What is the difference between supervised and unsupervised learning?', 'Supervised learning uses labeled data to train models for prediction/classification. Unsupervised learning finds patterns in unlabeled data through clustering or dimensionality reduction.', '2025-11-11 14:54:24'),
(10, 4, 'intermediate', 'Explain the concept of overfitting and how to prevent it.', 'Overfitting occurs when a model performs well on training data but poorly on new data. Prevention methods include cross-validation, regularization, early stopping, and more training data.', '2025-11-11 14:54:24'),
(11, 5, 'intermediate', 'What is Infrastructure as Code (IaC) and its benefits?', 'IaC manages infrastructure through code files rather than manual processes. Benefits include version control, reproducibility, consistency, and automated deployments.', '2025-11-11 14:54:24'),
(12, 5, 'advanced', 'Explain CI/CD pipelines and their components.', 'CI/CD automates code integration and deployment. Components include version control, automated testing, build automation, deployment stages, and monitoring.', '2025-11-11 14:54:24'),
(13, 6, 'easy', 'What are the differences between native and cross-platform mobile development?', 'Native development uses platform-specific languages (Swift/Kotlin) for better performance. Cross-platform uses shared code (React Native/Flutter) for faster development.', '2025-11-11 14:54:24'),
(14, 6, 'intermediate', 'How do you handle different screen sizes in mobile apps?', 'Use responsive layouts, density-independent pixels, flexible UI components, and adaptive design patterns to support various screen sizes and orientations.', '2025-11-11 14:54:24'),
(15, 7, 'easy', 'What is the difference between manual and automated testing?', 'Manual testing is performed by humans interacting with the application. Automated testing uses scripts and tools to execute tests automatically, faster and more consistently.', '2025-11-11 14:54:24'),
(16, 7, 'intermediate', 'Explain the test pyramid concept.', 'The test pyramid suggests having many unit tests at the base, fewer integration tests in the middle, and minimal UI tests at the top for optimal test coverage and efficiency.', '2025-11-11 14:54:24'),
(17, 9, 'easy', 'What is the difference between supervised and unsupervised learning?', 'Supervised learning uses labeled data to train models for prediction/classification. Unsupervised learning finds patterns in unlabeled data through clustering or dimensionality reduction.', '2025-11-11 14:56:06'),
(18, 9, 'easy', 'Explain what overfitting means in machine learning.', 'Overfitting occurs when a model performs well on training data but poorly on new, unseen data. The model has memorized the training data rather than learning generalizable patterns.', '2025-11-11 14:56:06'),
(19, 9, 'intermediate', 'What are the main steps in a typical machine learning pipeline?', 'Data collection → Data preprocessing → Feature engineering → Model selection → Training → Validation → Testing → Deployment → Monitoring', '2025-11-11 14:56:06'),
(20, 9, 'intermediate', 'Explain the bias-variance tradeoff.', 'Bias is error from overly simplistic assumptions. Variance is error from sensitivity to small fluctuations. High bias = underfitting, high variance = overfitting. Goal is to minimize both.', '2025-11-11 14:56:06'),
(21, 9, 'intermediate', 'What is cross-validation and why is it important?', 'Cross-validation splits data into k folds, trains on k-1 folds and tests on remaining fold, repeating k times. It provides better estimate of model performance and reduces overfitting.', '2025-11-11 14:56:06'),
(22, 9, 'advanced', 'Explain gradient descent and its variants.', 'Gradient descent optimizes model parameters by iteratively moving in the direction of steepest descent. Variants include SGD (stochastic), mini-batch, momentum, Adam, and AdaGrad.', '2025-11-11 14:56:06'),
(23, 9, 'advanced', 'What are neural networks and how do they learn?', 'Neural networks are inspired by biological neurons, with layers of nodes connected by weighted edges. They learn through backpropagation, adjusting weights based on prediction errors.', '2025-11-11 14:56:06'),
(24, 9, 'advanced', 'Explain the concept of regularization in machine learning.', 'Regularization prevents overfitting by adding penalty terms to the loss function. Common types: L1 (Lasso), L2 (Ridge), dropout, early stopping, and data augmentation.', '2025-11-11 14:56:06'),
(25, 9, 'easy', 'What is the difference between artificial intelligence, machine learning, and deep learning?', 'AI is the broader concept of machines mimicking human intelligence. Machine Learning is a subset of AI where algorithms learn patterns from data. Deep Learning is a subset of ML using neural networks with multiple layers to model complex patterns.', '2025-11-13 20:11:11'),
(26, 9, 'easy', 'Explain the difference between classification and regression problems.', 'Classification predicts discrete categories or classes (spam vs. not spam, dog vs. cat). Regression predicts continuous numerical values (house prices, temperature). Classification outputs probabilities or labels, regression outputs numerical values.', '2025-11-13 20:11:11'),
(27, 9, 'easy', 'What is training data and how is it used?', 'Training data is the dataset used to teach a machine learning model. It contains input features and known correct outputs (labels). The algorithm learns patterns from this data to make predictions on new, unseen data.', '2025-11-13 20:11:11'),
(28, 9, 'easy', 'What is the purpose of splitting data into training and testing sets?', 'Data splitting prevents overfitting and provides unbiased evaluation. Training set teaches the model, testing set evaluates performance on unseen data. This ensures the model generalizes well beyond the training examples.', '2025-11-13 20:11:11'),
(29, 9, 'easy', 'What are features in machine learning?', 'Features are individual measurable properties or characteristics of observed phenomena. They are the input variables used by algorithms to make predictions. Good feature selection is crucial for model performance.', '2025-11-13 20:11:11'),
(30, 9, 'intermediate', 'Explain different types of machine learning: supervised, unsupervised, and reinforcement learning.', 'Supervised learning uses labeled data for prediction (classification/regression). Unsupervised learning finds hidden patterns in unlabeled data (clustering/dimensionality reduction). Reinforcement learning learns through interaction with environment using rewards and penalties.', '2025-11-13 20:11:11'),
(31, 9, 'intermediate', 'What is feature engineering and why is it important?', 'Feature engineering involves creating, transforming, and selecting features to improve model performance. Techniques include normalization, encoding categorical variables, creating interaction terms, polynomial features, and dimensionality reduction. Good features are often more important than complex algorithms.', '2025-11-13 20:11:11'),
(32, 9, 'intermediate', 'Describe common evaluation metrics for classification models.', 'Accuracy measures overall correctness. Precision is true positives / (true positives + false positives). Recall is true positives / (true positives + false negatives). F1-score balances precision and recall. ROC-AUC measures classifier performance across thresholds.', '2025-11-13 20:11:11'),
(33, 9, 'intermediate', 'What is ensemble learning and what are its benefits?', 'Ensemble learning combines multiple models to improve performance. Methods include bagging (Random Forest), boosting (AdaBoost, XGBoost), and voting. Benefits: reduced variance, improved accuracy, better generalization, and increased robustness to outliers.', '2025-11-13 20:11:11'),
(34, 9, 'intermediate', 'Explain the curse of dimensionality and its impact on ML.', 'The curse of dimensionality refers to problems that arise when working with high-dimensional data. Issues include: sparse data, increased computational complexity, difficulty visualizing data, and reduced effectiveness of distance-based algorithms. Solutions include dimensionality reduction and feature selection.', '2025-11-13 20:11:11'),
(35, 9, 'intermediate', 'What is the difference between bagging and boosting?', 'Bagging trains multiple models in parallel on different subsets of data, then averages predictions (reduces variance). Boosting trains models sequentially, each correcting errors of previous models (reduces bias). Examples: Random Forest (bagging), AdaBoost/XGBoost (boosting).', '2025-11-13 20:11:11'),
(36, 9, 'advanced', 'Explain different optimization algorithms used in machine learning.', 'Gradient Descent updates parameters in direction of steepest descent. SGD uses mini-batches for efficiency. Adam adapts learning rates per parameter using momentum and RMSprop. AdaGrad adapts learning rates based on historical gradients. Each has trade-offs in convergence speed and stability.', '2025-11-13 20:11:11'),
(37, 9, 'advanced', 'What are the challenges in deploying machine learning models to production?', 'Challenges include: model versioning and rollback, handling data drift, ensuring scalability and latency requirements, monitoring model performance, A/B testing, managing dependencies, security considerations, and maintaining reproducibility across environments.', '2025-11-13 20:11:11'),
(38, 9, 'advanced', 'Explain the bias-variance decomposition and its implications.', 'Bias is error from overly simplistic assumptions (underfitting). Variance is error from sensitivity to small fluctuations (overfitting). Total error = bias² + variance + irreducible error. Goal is to minimize total error by balancing bias-variance trade-off through model complexity tuning.', '2025-11-13 20:11:11'),
(39, 9, 'advanced', 'How do you handle imbalanced datasets in classification problems?', 'Techniques include: resampling (SMOTE, undersampling), cost-sensitive learning, ensemble methods, different evaluation metrics (F1, ROC-AUC), threshold tuning, and anomaly detection approaches. Choice depends on domain requirements and computational constraints.', '2025-11-13 20:11:11'),
(40, 9, 'advanced', 'What is transfer learning and when would you use it?', 'Transfer learning leverages pre-trained models on similar tasks to improve performance on new tasks with limited data. Common in deep learning with models like ResNet, BERT. Benefits: faster training, better performance with small datasets, reduced computational requirements.', '2025-11-13 20:11:11'),
(41, 9, 'advanced', 'Explain hyperparameter tuning techniques and their trade-offs.', 'Grid search exhaustively tests parameter combinations (slow but thorough). Random search samples randomly (more efficient). Bayesian optimization uses probabilistic models to guide search. Hyperband uses early stopping. Trade-offs involve computational cost vs. finding optimal parameters.', '2025-11-13 20:11:11'),
(42, 9, 'advanced', 'What is model interpretability and why is it important?', 'Model interpretability explains how models make decisions. Importance: regulatory compliance, debugging, trust, fairness auditing. Techniques include LIME, SHAP, feature importance, attention mechanisms, and inherently interpretable models like decision trees.', '2025-11-13 20:11:11'),
(43, 9, 'advanced', 'How do you detect and handle data drift in production ML systems?', 'Data drift occurs when input data distribution changes over time. Detection: statistical tests (KS test), monitoring feature distributions, performance degradation tracking. Solutions: model retraining, online learning, ensemble methods, drift-aware algorithms.', '2025-11-13 20:11:11');

-- --------------------------------------------------------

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

INSERT INTO `interview_sessions` (`id`, `user_id`, `role_id`, `duration_minutes`, `duration_seconds`, `questions_asked`, `questions_answered`, `overall_score`, `technical_score`, `behavioral_score`, `communication_score`, `content_accuracy_score`, `overall_rating`, `analysis_type`, `performance_data`, `session_id`, `started_at`, `completed_at`) VALUES
(2, 1, 9, 5, NULL, '[{\"id\": 19, \"question\": \"What are the main steps in a typical machine learning pipeline?\", \"expected_answer\": \"Data collection → Data preprocessing → Feature engineering → Model selection → Training → Validation → Testing → Deployment → Monitoring\", \"category\": \"technical\", \"expected_duration\": 120}, {\"id\": 17, \"question\": \"What is the difference between supervised and unsupervised learning?\", \"expected_answer\": \"Supervised learning uses labeled data to train models for prediction/classification. Unsupervised learning finds patterns in unlabeled data through clustering or dimensionality reduction.\", \"category\": \"technical\", \"expected_duration\": 120}]', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, '3724f4b0-a995-45f9-bb2c-8edd59e5a48b', '2025-11-14 01:27:19', NULL),
(3, 1, 9, 5, 180, '[{\"id\": 22, \"question\": \"Explain gradient descent and its variants.\", \"expected_answer\": \"Gradient descent optimizes model parameters by iteratively moving in the direction of steepest descent. Variants include SGD (stochastic), mini-batch, momentum, Adam, and AdaGrad.\", \"category\": \"technical\", \"expected_duration\": 120}, {\"id\": 21, \"question\": \"What is cross-validation and why is it important?\", \"expected_answer\": \"Cross-validation splits data into k folds, trains on k-1 folds and tests on remaining fold, repeating k times. It provides better estimate of model performance and reduces overfitting.\", \"category\": \"technical\", \"expected_duration\": 120}]', 2, 58.70, 65.00, 62.00, 65.00, 51.00, 'below average', 'simplified_scoring', '{\"overall_performance\": {\"overall_score\": 58.7, \"overall_rating\": \"below average\", \"strengths\": [\"Communicated clearly throughout the session\", \"Demonstrated solid technical knowledge\"], \"improvement_areas\": [\"Continue practicing interview skills regularly\"], \"technical_score\": 65, \"behavioral_score\": 62, \"communication_score\": 65, \"content_accuracy_score\": 51, \"analysis_type\": \"simplified_scoring\"}, \"answer_analysis_summary\": {\"answers_analyzed\": 2, \"avg_answer_accuracy\": 45.9, \"avg_technical_accuracy\": 52.0, \"avg_completeness\": 48.4, \"avg_grammar_score\": 71.5, \"analysis_enabled\": true, \"note\": \"Basic analysis - AI enhancement unavailable\"}, \"session_info\": {\"questions_answered\": 2, \"analysis_successful\": 2, \"analysis_method\": \"simplified_scoring\", \"note\": \"Scores based on completion metrics due to AI analysis unavailability\"}}', '4ab0f1ad-fb2d-4d40-ac40-33ed8fc4c984', '2025-11-14 01:28:03', '2025-11-14 01:28:04');

-- --------------------------------------------------------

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
ALTER TABLE `users` AUTO_INCREMENT = 3;
ALTER TABLE `roles` AUTO_INCREMENT = 17;
ALTER TABLE `questions` AUTO_INCREMENT = 44;
ALTER TABLE `interview_sessions` AUTO_INCREMENT = 4;

-- Indexes for performance
ALTER TABLE `users` ADD INDEX `idx_email` (`email`);
ALTER TABLE `users` ADD INDEX `idx_username` (`username`);
ALTER TABLE `questions` ADD INDEX `idx_role_difficulty` (`role_id`, `difficulty`);
ALTER TABLE `interview_sessions` ADD INDEX `idx_user_status` (`user_id`, `overall_rating`);
ALTER TABLE `session_questions` ADD INDEX `idx_session_order` (`session_id`, `question_order`);

SET FOREIGN_KEY_CHECKS = 1;
COMMIT;