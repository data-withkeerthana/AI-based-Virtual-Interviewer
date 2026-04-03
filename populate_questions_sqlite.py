#!/usr/bin/env python3
"""
Script to populate the SQLite database with questions
"""

import os
import sys
import sqlite3

# Add backend to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from config.database_sqlite import execute_query

def populate_questions():
    """Populate database with questions and roles"""

    print("🗄️  Populating database with questions and roles...")

    # Roles data
    roles_data = [
        ("Frontend Developer", "Develops user interfaces and client-side applications"),
        ("Backend Developer", "Develops server-side logic and APIs"),
        ("Full Stack Developer", "Works on both frontend and backend development"),
        ("Data Scientist", "Analyzes data and builds predictive models"),
        ("DevOps Engineer", "Manages infrastructure, deployment pipelines, and ensures reliable software delivery"),
        ("Mobile Developer", "Creates mobile applications for iOS, Android, and cross-platform solutions"),
        ("QA Engineer", "Tests software for quality assurance, creates test plans, and ensures product reliability"),
        ("Software Architect", "Designs high-level software architecture and makes technical decisions for complex systems"),
        ("Machine Learning Engineer", "Implements ML models in production, builds ML pipelines, and scales ML systems"),
        ("Cloud Engineer", "Manages cloud infrastructure, implements cloud solutions, and ensures scalability"),
        ("Product Manager", "Defines product strategy, requirements, and coordinates between technical and business teams"),
        ("Business Analyst", "Analyzes business processes, requirements, and bridges gap between business and technical teams"),
        ("Cybersecurity Analyst", "Protects systems from security threats, implements security measures, and monitors for vulnerabilities"),
        ("Database Administrator", "Manages and maintains database systems, ensures performance and data integrity"),
        ("Financial Analyst", "Analyzes financial data, creates models, and provides insights for investment and business decisions"),
        ("Sales Representative", "Manages client relationships, drives revenue growth, and closes deals using consultative selling approaches")
    ]

    # Insert roles
    for role_name, description in roles_data:
        try:
            execute_query(
                "INSERT OR REPLACE INTO roles (role_name, description) VALUES (?, ?)",
                (role_name, description)
            )
        except Exception as e:
            print(f"Error inserting role {role_name}: {e}")

    print(f"✅ Inserted {len(roles_data)} roles")

    # Sample questions for different roles
    questions_data = [
        # Backend Developer Questions
        {
            "role": "Backend Developer",
            "difficulty": "intermediate",
            "question": "What is the difference between SQL and NoSQL databases?",
            "answer": "SQL databases are relational, use structured schemas, and support ACID transactions. NoSQL databases are non-relational, have flexible schemas, and are designed for horizontal scaling."
        },
        {
            "role": "Backend Developer",
            "difficulty": "intermediate",
            "question": "Explain the concept of database indexing and its impact on performance.",
            "answer": "Database indexing creates data structures that improve query performance by providing faster data retrieval paths. Indexes speed up SELECT operations but slow down INSERT, UPDATE, and DELETE operations."
        },
        {
            "role": "Backend Developer",
            "difficulty": "advanced",
            "question": "What are RESTful APIs and what are the key principles?",
            "answer": "REST is an architectural style for web services. Key principles include: stateless communication, uniform interface using HTTP methods, resource-based URLs, representation through JSON/XML."
        },

        # Frontend Developer Questions
        {
            "role": "Frontend Developer",
            "difficulty": "easy",
            "question": "What is the difference between HTML, CSS, and JavaScript?",
            "answer": "HTML provides structure, CSS handles styling and layout, JavaScript adds interactivity and dynamic behavior to web pages."
        },
        {
            "role": "Frontend Developer",
            "difficulty": "intermediate",
            "question": "Explain the concept of responsive web design.",
            "answer": "Responsive web design ensures websites work well on various devices and screen sizes using flexible layouts, media queries, and fluid grids."
        },
        {
            "role": "Frontend Developer",
            "difficulty": "advanced",
            "question": "What is the Virtual DOM and how does it improve performance?",
            "answer": "Virtual DOM is a JavaScript representation of the actual DOM. It allows frameworks like React to efficiently update only changed elements instead of re-rendering the entire page."
        },

        # Full Stack Developer Questions
        {
            "role": "Full Stack Developer",
            "difficulty": "intermediate",
            "question": "How do you handle state management in a full-stack application?",
            "answer": "State can be managed using frontend stores (Redux, Zustand), backend sessions, databases, and caching layers. Choose based on data scope and persistence needs."
        },
        {
            "role": "Full Stack Developer",
            "difficulty": "advanced",
            "question": "Explain the process of deploying a full-stack application.",
            "answer": "Deployment involves building the frontend, configuring the backend server, setting up databases, configuring reverse proxy, SSL certificates, and monitoring."
        },

        # Data Scientist Questions
        {
            "role": "Data Scientist",
            "difficulty": "easy",
            "question": "What is the difference between supervised and unsupervised learning?",
            "answer": "Supervised learning uses labeled data to train models for prediction/classification. Unsupervised learning finds patterns in unlabeled data through clustering or dimensionality reduction."
        },
        {
            "role": "Data Scientist",
            "difficulty": "intermediate",
            "question": "Explain the concept of overfitting and how to prevent it.",
            "answer": "Overfitting occurs when a model performs well on training data but poorly on new data. Prevention methods include cross-validation, regularization, early stopping, and more training data."
        },

        # DevOps Engineer Questions
        {
            "role": "DevOps Engineer",
            "difficulty": "intermediate",
            "question": "What is Infrastructure as Code (IaC) and its benefits?",
            "answer": "IaC manages infrastructure through code files rather than manual processes. Benefits include version control, reproducibility, consistency, and automated deployments."
        },
        {
            "role": "DevOps Engineer",
            "difficulty": "advanced",
            "question": "Explain CI/CD pipelines and their components.",
            "answer": "CI/CD automates code integration and deployment. Components include version control, automated testing, build automation, deployment stages, and monitoring."
        },

        # Mobile Developer Questions
        {
            "role": "Mobile Developer",
            "difficulty": "easy",
            "question": "What are the differences between native and cross-platform mobile development?",
            "answer": "Native development uses platform-specific languages (Swift/Kotlin) for better performance. Cross-platform uses shared code (React Native/Flutter) for faster development."
        },
        {
            "role": "Mobile Developer",
            "difficulty": "intermediate",
            "question": "How do you handle different screen sizes in mobile apps?",
            "answer": "Use responsive layouts, density-independent pixels, flexible UI components, and adaptive design patterns to support various screen sizes and orientations."
        },

        # QA Engineer Questions
        {
            "role": "QA Engineer",
            "difficulty": "easy",
            "question": "What is the difference between manual and automated testing?",
            "answer": "Manual testing is performed by humans interacting with the application. Automated testing uses scripts and tools to execute tests automatically, faster and more consistently."
        },
        {
            "role": "QA Engineer",
            "difficulty": "intermediate",
            "question": "Explain the test pyramid concept.",
            "answer": "The test pyramid suggests having many unit tests at the base, fewer integration tests in the middle, and minimal UI tests at the top for optimal test coverage and efficiency."
        }
    ]

    # Insert questions
    questions_inserted = 0
    for q in questions_data:
        try:
            # Get role ID
            role_result = execute_query(
                "SELECT id FROM roles WHERE role_name = ?",
                (q["role"],),
                fetch=True
            )

            if role_result:
                role_id = role_result[0]["id"]
                execute_query(
                    "INSERT INTO questions (role_id, difficulty, question, answer) VALUES (?, ?, ?, ?)",
                    (role_id, q["difficulty"], q["question"], q["answer"])
                )
                questions_inserted += 1
            else:
                print(f"⚠️  Role not found: {q['role']}")

        except Exception as e:
            print(f"Error inserting question: {e}")

    print(f"✅ Inserted {questions_inserted} questions")

    # Verify data
    try:
        role_count = execute_query("SELECT COUNT(*) as count FROM roles", fetch=True)[0]["count"]
        question_count = execute_query("SELECT COUNT(*) as count FROM questions", fetch=True)[0]["count"]

        print(f"\n📊 Database Summary:")
        print(f"   Roles: {role_count}")
        print(f"   Questions: {question_count}")
        print(f"✅ Database population complete!")

    except Exception as e:
        print(f"Error verifying data: {e}")

def main():
    """Main function"""
    print("🚀 Starting database population...")

    try:
        from config.database_sqlite import init_db
        init_db()
        print("✅ Database initialized")
    except Exception as e:
        print(f"❌ Database initialization failed: {e}")
        return

    populate_questions()

if __name__ == "__main__":
    main()