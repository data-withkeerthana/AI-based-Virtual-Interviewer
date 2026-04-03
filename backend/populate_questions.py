#!/usr/bin/env python3
"""
Script to populate the database with questions extracted from the JavaScript file
"""

import mysql.connector
import os
from typing import List, Dict

# Database configuration
DB_CONFIG = {
    'host': os.environ.get('MYSQL_HOST', 'localhost'),
    'user': os.environ.get('MYSQL_USER', 'root'),
    'password': os.environ.get('MYSQL_PASSWORD', 'interview_tool'),
    'database': os.environ.get('MYSQL_DB', 'interview_db')
}

# Roles and their questions data extracted from JavaScript
ROLES_DATA = {
    'Backend Developer': [
        {
            "question": "What is the difference between SQL and NoSQL databases?",
            "answer": "SQL databases are relational, use structured schemas, and support ACID transactions. NoSQL databases are non-relational, have flexible schemas, and are designed for horizontal scaling. SQL is better for complex queries and transactions, while NoSQL excels at handling large volumes of unstructured data."
        },
        {
            "question": "Explain the concept of database indexing and its impact on performance.",
            "answer": "Database indexing creates data structures that improve query performance by providing faster data retrieval paths. Indexes speed up SELECT operations but slow down INSERT, UPDATE, and DELETE operations. They consume additional storage space but can dramatically reduce query execution time for large datasets."
        },
        {
            "question": "What are RESTful APIs and what are the key principles?",
            "answer": "REST (Representational State Transfer) is an architectural style for web services. Key principles include: stateless communication, uniform interface using HTTP methods (GET, POST, PUT, DELETE), resource-based URLs, representation through JSON/XML, and layered system architecture."
        },
        {
            "question": "How do you handle authentication and authorization in web applications?",
            "answer": "Authentication verifies user identity using methods like JWT tokens, sessions, or OAuth. Authorization determines what authenticated users can access using role-based access control (RBAC), permissions, or access control lists. Security measures include password hashing, token expiration, and HTTPS encryption."
        },
        {
            "question": "Explain the difference between monolithic and microservices architecture.",
            "answer": "Monolithic architecture builds applications as single deployable units, while microservices break applications into small, independent services. Microservices offer better scalability and technology diversity but introduce complexity in communication, data consistency, and deployment management."
        },
        {
            "question": "What is caching and how would you implement it in a web application?",
            "answer": "Caching stores frequently accessed data in memory for faster retrieval. Implementation strategies include browser caching, CDNs, application-level caching (Redis, Memcached), and database query caching. Cache invalidation strategies include TTL expiration, write-through, and cache-aside patterns."
        },
        {
            "question": "How do you ensure data consistency in distributed systems?",
            "answer": "Data consistency in distributed systems can be achieved through ACID transactions, eventual consistency models, distributed consensus algorithms (Raft, Paxos), two-phase commit protocols, and saga patterns. Trade-offs exist between consistency, availability, and partition tolerance (CAP theorem)."
        },
        {
            "question": "What are design patterns and can you explain a few commonly used ones?",
            "answer": "Design patterns are reusable solutions to common programming problems. Common patterns include: Singleton (single instance), Factory (object creation), Observer (event handling), Strategy (algorithm selection), and Repository (data access abstraction). They improve code maintainability and reusability."
        },
        {
            "question": "How do you handle errors and exceptions in backend applications?",
            "answer": "Error handling involves try-catch blocks, custom exception classes, logging mechanisms, and graceful degradation. Best practices include specific error types, meaningful error messages, proper HTTP status codes, centralized error handling middleware, and monitoring/alerting systems."
        },
        {
            "question": "What is load balancing and what are different load balancing strategies?",
            "answer": "Load balancing distributes incoming requests across multiple servers to ensure high availability and performance. Strategies include round-robin, weighted round-robin, least connections, IP hash, and geographic routing. Load balancers can be hardware-based, software-based, or cloud-managed."
        },
        {
            "question": "Explain database transactions and ACID properties.",
            "answer": "Database transactions are units of work that maintain data integrity. ACID properties ensure: Atomicity (all-or-nothing execution), Consistency (valid state transitions), Isolation (concurrent transaction separation), and Durability (permanent change persistence). These properties guarantee reliable database operations."
        },
        {
            "question": "How do you optimize database queries for better performance?",
            "answer": "Query optimization includes: creating appropriate indexes, avoiding N+1 queries, using query profiling tools, optimizing JOIN operations, implementing connection pooling, denormalizing when necessary, and using database-specific optimization features like query hints and execution plans."
        },
        {
            "question": "What is API rate limiting and how would you implement it?",
            "answer": "API rate limiting controls the number of requests a client can make within a time period. Implementation strategies include token bucket, sliding window, and fixed window algorithms. Can be implemented using Redis counters, API gateways, or middleware with headers like X-RateLimit-Limit and X-RateLimit-Remaining."
        },
        {
            "question": "How do you secure backend APIs from common vulnerabilities?",
            "answer": "API security measures include: input validation and sanitization, SQL injection prevention through parameterized queries, XSS protection, CSRF tokens, proper authentication/authorization, HTTPS encryption, rate limiting, and following OWASP security guidelines."
        },
        {
            "question": "What are message queues and when would you use them?",
            "answer": "Message queues enable asynchronous communication between services by storing messages until they're processed. Use cases include decoupling services, handling traffic spikes, implementing task queues, and ensuring reliable message delivery. Popular solutions include RabbitMQ, Apache Kafka, and cloud-based queues."
        }
    ],
    'Frontend Developer': [
        {
            "question": "What is the difference between let, const, and var in JavaScript?",
            "answer": "let and const are block-scoped and were introduced in ES6, while var is function-scoped. const cannot be reassigned after declaration, but let can be. var declarations are hoisted and initialized with undefined, while let and const are hoisted but not initialized."
        },
        {
            "question": "Explain the concept of closures in JavaScript.",
            "answer": "A closure is formed when a function is defined inside another function and has access to the outer function's variables. The inner function retains access to these variables even after the outer function has finished executing. This creates a 'closed-over' environment."
        },
        {
            "question": "What is the virtual DOM in React and why is it useful?",
            "answer": "The virtual DOM is a JavaScript representation of the actual DOM. React uses it to optimize rendering by comparing (diffing) the new virtual DOM with the previous version and only updating the parts that have changed. This makes updates more efficient than directly manipulating the DOM."
        },
        {
            "question": "How does event delegation work in JavaScript?",
            "answer": "Event delegation leverages event bubbling to handle events at a higher level in the DOM than the element on which the event originated. Instead of attaching event listeners to each child element, you attach a single listener to a parent element and determine which child triggered the event."
        },
        {
            "question": "What are the differences between == and === in JavaScript?",
            "answer": "== performs type coercion and compares values after converting them to the same type, while === (strict equality) compares both value and type without any conversion. === is generally preferred as it's more predictable and avoids unexpected type conversions."
        },
        {
            "question": "What is responsive web design and how do you implement it?",
            "answer": "Responsive web design creates websites that adapt to different screen sizes and devices. Implementation includes flexible grid layouts, media queries, relative units (em, rem, %), flexible images, and mobile-first design approaches. CSS frameworks like Bootstrap can help streamline the process."
        },
        {
            "question": "Explain the concept of hoisting in JavaScript.",
            "answer": "Hoisting is JavaScript's behavior of moving variable and function declarations to the top of their scope during compilation. Variables declared with var are hoisted and initialized with undefined, while let and const are hoisted but not initialized, creating a temporal dead zone."
        },
        {
            "question": "What is the event loop in JavaScript?",
            "answer": "The event loop is the mechanism that handles asynchronous operations in JavaScript. It continuously checks the call stack and task queue, moving tasks from the queue to the stack when the stack is empty, enabling non-blocking execution of asynchronous code."
        },
        {
            "question": "How do you optimize web page performance?",
            "answer": "Web performance optimization includes: minimizing HTTP requests, optimizing images, using CSS/JavaScript minification, implementing caching strategies, using CDNs, reducing server response time, optimizing critical rendering path, and implementing lazy loading for images and content."
        },
        {
            "question": "What are JavaScript promises and how do they work?",
            "answer": "Promises represent eventual completion or failure of asynchronous operations. They have three states: pending, fulfilled, or rejected. Promises can be chained using .then() and .catch(), and can be used with async/await for cleaner asynchronous code."
        },
        {
            "question": "Explain CSS Flexbox and CSS Grid layout systems.",
            "answer": "Flexbox is designed for one-dimensional layouts (rows or columns) with features like flexible item sizing, alignment, and space distribution. CSS Grid is for two-dimensional layouts with explicit row and column definitions. Both provide powerful responsive layout capabilities."
        },
        {
            "question": "What are React hooks and how do they change component development?",
            "answer": "React hooks are functions that let you use state and lifecycle features in functional components. Common hooks include useState, useEffect, and useContext. They eliminate the need for class components in most cases and make component logic more reusable."
        },
        {
            "question": "How does browser caching work and how can you control it?",
            "answer": "Browser caching stores web resources locally to improve load times. Control mechanisms include HTTP headers (Cache-Control, Expires, ETag), versioning strategies, and service workers. Proper cache strategies balance performance with content freshness."
        },
        {
            "question": "What is webpack and how does it help in modern web development?",
            "answer": "Webpack is a module bundler that packages JavaScript modules and assets for web applications. It provides features like code splitting, hot module replacement, asset optimization, and plugin ecosystem. It enables modern development practices like ES6 modules and component-based architecture."
        },
        {
            "question": "How do you ensure web accessibility in your applications?",
            "answer": "Web accessibility ensures applications are usable by people with disabilities. Best practices include semantic HTML, proper ARIA attributes, keyboard navigation support, sufficient color contrast, alt text for images, and testing with screen readers."
        }
    ],
    'Data Scientist': [
        {
            "question": "Explain the difference between supervised and unsupervised learning.",
            "answer": "Supervised learning uses labeled training data to learn a mapping between inputs and outputs (classification/regression). Unsupervised learning finds patterns in data without labeled examples (clustering, dimensionality reduction). Semi-supervised learning combines both approaches."
        },
        {
            "question": "What is overfitting and how do you prevent it?",
            "answer": "Overfitting occurs when a model learns training data too well, including noise, resulting in poor generalization to new data. Prevention techniques include cross-validation, regularization (L1/L2), dropout, early stopping, data augmentation, and using simpler models with fewer parameters."
        },
        {
            "question": "How do you handle missing data in a dataset?",
            "answer": "Missing data can be handled by: deletion (listwise/pairwise), imputation (mean, median, mode, forward fill, backward fill), advanced imputation (KNN, regression), or using algorithms that handle missing values natively. Choice depends on missingness pattern and amount."
        },
        {
            "question": "Explain the bias-variance tradeoff in machine learning.",
            "answer": "Bias is error from oversimplified assumptions, variance is error from sensitivity to training data variations. High bias leads to underfitting, high variance to overfitting. Optimal models balance both to minimize total error. Techniques like ensemble methods help manage this tradeoff."
        },
        {
            "question": "What are the assumptions of linear regression?",
            "answer": "Linear regression assumes: linearity (relationship between variables is linear), independence of errors, homoscedasticity (constant variance of errors), normality of errors, and no multicollinearity between predictors. Violations can be diagnosed and addressed through various techniques."
        },
        {
            "question": "How do you evaluate the performance of a classification model?",
            "answer": "Classification metrics include accuracy, precision, recall, F1-score, ROC-AUC, confusion matrix, and classification report. Choice depends on problem requirements: precision for minimizing false positives, recall for minimizing false negatives, F1-score for balanced measure."
        },
        {
            "question": "What is feature engineering and why is it important?",
            "answer": "Feature engineering involves creating, transforming, and selecting features to improve model performance. Techniques include normalization, encoding categorical variables, creating interaction terms, polynomial features, and dimensionality reduction. Good features are often more important than complex algorithms."
        },
        {
            "question": "Explain the concept of cross-validation.",
            "answer": "Cross-validation evaluates model performance by splitting data into multiple train-test sets. K-fold CV divides data into k subsets, training on k-1 and testing on 1, repeated k times. It provides more robust performance estimates and helps detect overfitting."
        },
        {
            "question": "What is the Central Limit Theorem and why is it important?",
            "answer": "The Central Limit Theorem states that the distribution of sample means approaches normal distribution as sample size increases, regardless of the original distribution. It's fundamental to statistical inference, confidence intervals, and hypothesis testing in data analysis."
        },
        {
            "question": "How do you choose between different machine learning algorithms?",
            "answer": "Algorithm selection depends on: data size and type, problem type (classification/regression), interpretability requirements, performance needs, training time constraints, and data characteristics. Start with simple models, then increase complexity if needed, using cross-validation for comparison."
        },
        {
            "question": "What is regularization and when would you use it?",
            "answer": "Regularization adds penalty terms to loss functions to prevent overfitting. L1 (Lasso) promotes sparsity by setting coefficients to zero, L2 (Ridge) shrinks coefficients toward zero. Use when model is overfitting, when you have many features, or want feature selection."
        },
        {
            "question": "Explain the concept of ensemble methods.",
            "answer": "Ensemble methods combine multiple models to improve performance. Bagging (Random Forest) reduces variance by training models on different data subsets. Boosting (AdaBoost, XGBoost) reduces bias by sequentially training models to correct previous errors. Voting combines predictions from different algorithms."
        },
        {
            "question": "How do you handle imbalanced datasets?",
            "answer": "Techniques for imbalanced data include: resampling (oversampling minority class, undersampling majority class), SMOTE for synthetic examples, cost-sensitive learning, ensemble methods, and different evaluation metrics (precision, recall, F1-score, AUC) rather than accuracy."
        },
        {
            "question": "What is A/B testing and how do you analyze its results?",
            "answer": "A/B testing compares two versions by randomly assigning users to control/treatment groups. Analysis involves calculating statistical significance using t-tests or chi-square tests, determining effect size, calculating confidence intervals, and ensuring sufficient sample size and power."
        },
        {
            "question": "How do you ensure reproducibility in data science projects?",
            "answer": "Reproducibility practices include: version control for code and data, virtual environments for dependencies, random seed setting, documented preprocessing steps, automated pipelines, containerization (Docker), and comprehensive documentation of methodology and assumptions."
        }
    ],
    'Business Analyst': [
        {
            "question": "How do you gather and document business requirements?",
            "answer": "Requirements gathering involves stakeholder interviews, workshops, document analysis, observation, surveys, and prototyping. Documentation includes business requirements documents (BRD), functional specifications, use cases, user stories, process flows, and acceptance criteria. Key is to ensure completeness, clarity, and traceability."
        },
        {
            "question": "What is the difference between functional and non-functional requirements?",
            "answer": "Functional requirements define what the system should do - specific behaviors, features, and capabilities. Non-functional requirements define how the system should perform - quality attributes like performance, security, usability, reliability, scalability, and maintainability."
        },
        {
            "question": "Explain the concept of stakeholder analysis and why it's important.",
            "answer": "Stakeholder analysis identifies all parties affected by a project, assesses their influence, interest, and impact. It includes mapping stakeholders by power/interest grid, understanding their needs and concerns, and developing communication strategies. Critical for project success and change management."
        },
        {
            "question": "How do you prioritize requirements when resources are limited?",
            "answer": "Prioritization techniques include MoSCoW method (Must have, Should have, Could have, Won't have), Kano model, value vs effort matrix, business value scoring, and stakeholder voting. Consider business impact, dependencies, risk, cost, and timeline constraints."
        },
        {
            "question": "What is process mapping and how do you conduct it?",
            "answer": "Process mapping visually documents current (AS-IS) and future (TO-BE) business processes. Steps include defining scope, identifying process steps, documenting inputs/outputs, mapping decision points, identifying pain points, and creating flowcharts or swim lane diagrams using tools like Visio or Lucidchart."
        },
        {
            "question": "How do you handle conflicting requirements from different stakeholders?",
            "answer": "Address conflicts through stakeholder meetings, impact analysis, compromise solutions, escalation to project sponsors, clear communication of trade-offs, and documenting decisions. Focus on business objectives and find win-win solutions while maintaining relationships."
        },
        {
            "question": "What is gap analysis and when would you use it?",
            "answer": "Gap analysis compares current state vs desired future state to identify differences and improvement opportunities. Used in system implementations, process improvements, and strategic planning. Involves documenting current capabilities, defining target state, and creating action plans to bridge gaps."
        },
        {
            "question": "Explain different types of testing that business analysts are involved in.",
            "answer": "BAs participate in User Acceptance Testing (UAT), System Integration Testing (SIT), creating test scenarios and cases, defining acceptance criteria, reviewing test results, and ensuring requirements are met. Also involved in test planning and defect validation."
        }
    ],
    'Data Analyst': [
        {
            "question": "How do you approach data quality assessment?",
            "answer": "Data quality assessment involves checking completeness, accuracy, consistency, timeliness, and validity. Use profiling tools, statistical analysis, validation rules, and business rule verification. Document data lineage, identify anomalies, and establish quality metrics and monitoring processes."
        },
        {
            "question": "What's the difference between descriptive, diagnostic, predictive, and prescriptive analytics?",
            "answer": "Descriptive: What happened (reports, dashboards). Diagnostic: Why it happened (drill-down analysis). Predictive: What might happen (forecasting, machine learning). Prescriptive: What should be done (optimization, recommendations). Each builds on the previous level of analytical maturity."
        },
        {
            "question": "How do you handle missing data in your analysis?",
            "answer": "Strategies include deletion (listwise/pairwise), imputation (mean, median, mode, regression), using algorithms that handle missing values, and creating missing value indicators. Choice depends on missing data pattern (MCAR, MAR, MNAR), amount of missing data, and analysis requirements."
        },
        {
            "question": "Explain your process for creating effective data visualizations.",
            "answer": "Start with understanding audience and purpose, choose appropriate chart types for data patterns, follow design principles (simplicity, clarity, accuracy), use color effectively, provide context with titles and labels, and iterate based on feedback. Tools include Tableau, Power BI, Python/R visualizations."
        },
        {
            "question": "How do you ensure your analysis is statistically valid?",
            "answer": "Use appropriate statistical tests, check assumptions (normality, independence), determine adequate sample sizes, control for confounding variables, apply multiple testing corrections when needed, validate findings with cross-validation or holdout sets, and clearly communicate limitations and confidence levels."
        }
    ],
    'Financial Analyst': [
        {
            "question": "How do you perform financial statement analysis?",
            "answer": "Financial statement analysis involves horizontal analysis (year-over-year changes), vertical analysis (common-size statements), ratio analysis (liquidity, profitability, efficiency, leverage ratios), trend analysis, and benchmarking against industry standards. Key is to identify patterns, strengths, weaknesses, and areas for improvement."
        },
        {
            "question": "Explain the different valuation methods you would use.",
            "answer": "Valuation methods include DCF (Discounted Cash Flow), comparable company analysis (trading multiples), precedent transaction analysis, asset-based valuation, and dividend discount model. Choice depends on company stage, industry, available data, and purpose of valuation."
        },
        {
            "question": "How do you build a financial model?",
            "answer": "Financial modeling starts with historical data analysis, assumptions development, building income statement, balance sheet, and cash flow projections. Include sensitivity analysis, scenario planning, and validation checks. Use Excel best practices with clear structure, documentation, and error checking."
        }
    ],
    'DevOps Engineer': [
        {
            "question": "Explain the CI/CD pipeline and its benefits.",
            "answer": "CI/CD automates software delivery through Continuous Integration (automated testing of code changes) and Continuous Deployment (automated release to production). Benefits include faster delivery, reduced errors, improved quality, quick feedback, and better collaboration between teams."
        },
        {
            "question": "How do you implement infrastructure as code?",
            "answer": "Infrastructure as Code uses tools like Terraform, CloudFormation, or Ansible to define infrastructure in code. Benefits include version control, reproducibility, consistency, and automation. Best practices include modular design, state management, and automated testing of infrastructure changes."
        },
        {
            "question": "Describe your approach to monitoring and alerting.",
            "answer": "Monitoring strategy includes application metrics, infrastructure metrics, logs, and traces. Use tools like Prometheus, Grafana, ELK stack, or cloud-native solutions. Implement meaningful alerts based on SLIs/SLOs, reduce alert fatigue, and ensure proper escalation procedures."
        }
    ],
    'QA Engineer': [
        {
            "question": "What is your approach to test case design?",
            "answer": "Test case design involves requirement analysis, risk assessment, boundary value analysis, equivalence partitioning, and error guessing. Create test cases covering positive/negative scenarios, edge cases, and integration points. Prioritize based on business impact and risk."
        },
        {
            "question": "How do you implement test automation?",
            "answer": "Test automation strategy includes identifying suitable test cases (stable, repetitive, high-value), selecting appropriate tools (Selenium, Cypress, API testing tools), creating maintainable test scripts, implementing page object model, and integrating with CI/CD pipeline."
        },
        {
            "question": "Explain different types of testing you perform.",
            "answer": "Testing types include functional (unit, integration, system, acceptance), non-functional (performance, security, usability), and specialized testing (API, mobile, cross-browser). Each serves different purposes in ensuring software quality and meeting requirements."
        }
    ]
}

def create_connection():
    """Create database connection"""
    try:
        connection = mysql.connector.connect(**DB_CONFIG)
        return connection
    except mysql.connector.Error as error:
        print(f"Error connecting to MySQL: {error}")
        return None

def insert_role(cursor, role_name: str, description: str = "") -> int:
    """Insert a role and return its ID"""
    try:
        # Check if role already exists
        cursor.execute("SELECT id FROM roles WHERE role_name = ?", (role_name,))
        result = cursor.fetchone()

        if result:
            print(f"Role '{role_name}' already exists with ID {result[0]}")
            return result[0]

        # Insert new role
        cursor.execute(
            "INSERT INTO roles (role_name, description) VALUES (?, ?)",
            (role_name, description)
        )
        role_id = cursor.lastrowid
        print(f"Inserted role '{role_name}' with ID {role_id}")
        return role_id

    except mysql.connector.Error as error:
        print(f"Error inserting role '{role_name}': {error}")
        return None

def insert_question(cursor, role_id: int, question: str, answer: str, difficulty: str = 'intermediate'):
    """Insert a question"""
    try:
        cursor.execute(
            "INSERT INTO questions (role_id, difficulty, question, answer) VALUES (?, ?, ?, ?)",
            (role_id, difficulty, question, answer)
        )
        question_id = cursor.lastrowid
        print(f"Inserted question with ID {question_id}")
        return question_id

    except mysql.connector.Error as error:
        print(f"Error inserting question: {error}")
        return None

def populate_database():
    """Main function to populate the database"""
    connection = create_connection()
    if not connection:
        return

    try:
        cursor = connection.cursor()

        # Process each role and its questions
        for role_name, questions in ROLES_DATA.items():
            print(f"\n=== Processing {role_name} ===")

            # Create role description based on role name
            descriptions = {
                'Backend Developer': 'Server-side development, APIs, databases, and system architecture',
                'Frontend Developer': 'User interface development, JavaScript, React, and web technologies',
                'Data Scientist': 'Machine learning, statistical analysis, and data modeling',
                'Business Analyst': 'Requirements gathering, process analysis, and stakeholder management',
                'Data Analyst': 'Data analysis, visualization, and statistical reporting',
                'Financial Analyst': 'Financial modeling, valuation, and statement analysis',
                'DevOps Engineer': 'Infrastructure automation, CI/CD, and deployment strategies',
                'QA Engineer': 'Quality assurance, testing strategies, and automation'
            }

            description = descriptions.get(role_name, f"Professional role in {role_name}")

            # Insert role and get ID
            role_id = insert_role(cursor, role_name, description)
            if not role_id:
                continue

            # Insert questions for this role
            for question_data in questions:
                insert_question(
                    cursor,
                    role_id,
                    question_data['question'],
                    question_data['answer'],
                    'intermediate'  # All questions are intermediate difficulty
                )

        # Commit all changes
        connection.commit()
        print(f"\n✅ Successfully populated database with {len(ROLES_DATA)} roles and their questions!")

        # Display summary
        cursor.execute("SELECT COUNT(*) FROM roles")
        role_count = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM questions")
        question_count = cursor.fetchone()[0]

        print(f"📊 Database Summary:")
        print(f"   - Total roles: {role_count}")
        print(f"   - Total questions: {question_count}")

    except mysql.connector.Error as error:
        print(f"Error during database operations: {error}")
        connection.rollback()

    finally:
        cursor.close()
        connection.close()

if __name__ == "__main__":
    print("🚀 Starting database population...")
    populate_database()
    print("✨ Database population completed!")