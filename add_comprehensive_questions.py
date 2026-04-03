#!/usr/bin/env python3
"""
Script to add comprehensive questions for all roles
Ensures each role has at least 10 questions across easy, intermediate, and advanced levels
"""

import os
import sys

# Add backend to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from config.database_sqlite import execute_query

def add_comprehensive_questions():
    """Add comprehensive questions for all roles"""

    print("🚀 Adding comprehensive questions for all roles...")

    # Define questions for each role
    role_questions = {
        # Frontend Developer (Role ID: 1) - needs 7 more
        1: [
            {
                "difficulty": "easy",
                "question": "What is the box model in CSS?",
                "answer": "The CSS box model describes how elements are structured with content, padding, border, and margin. It determines how much space an element takes up and how it's positioned."
            },
            {
                "difficulty": "easy",
                "question": "What is the difference between let, const, and var in JavaScript?",
                "answer": "var is function-scoped and hoisted, let is block-scoped and not hoisted, const is block-scoped, not hoisted, and cannot be reassigned after declaration."
            },
            {
                "difficulty": "intermediate",
                "question": "Explain event delegation in JavaScript.",
                "answer": "Event delegation uses event bubbling to handle events at a parent element instead of individual child elements. This improves performance and handles dynamically added elements."
            },
            {
                "difficulty": "intermediate",
                "question": "What are CSS Grid and Flexbox, and when would you use each?",
                "answer": "CSS Grid is for 2D layouts (rows and columns), ideal for complex page layouts. Flexbox is for 1D layouts (row or column), perfect for component alignment and distribution."
            },
            {
                "difficulty": "intermediate",
                "question": "What is the difference between == and === in JavaScript?",
                "answer": "== performs type coercion and compares values after conversion. === performs strict comparison without type coercion, comparing both value and type."
            },
            {
                "difficulty": "advanced",
                "question": "Explain how JavaScript closures work and provide a practical example.",
                "answer": "Closures allow inner functions to access variables from outer functions even after the outer function returns. Used for data privacy, module patterns, and callbacks."
            },
            {
                "difficulty": "advanced",
                "question": "What are Web Components and how do they work?",
                "answer": "Web Components are reusable custom HTML elements using Custom Elements, Shadow DOM, and HTML Templates. They provide encapsulation and reusability across frameworks."
            }
        ],

        # Backend Developer (Role ID: 2) - needs 7 more
        2: [
            {
                "difficulty": "easy",
                "question": "What is an API and what does REST stand for?",
                "answer": "API (Application Programming Interface) allows software components to communicate. REST (Representational State Transfer) is an architectural style for designing web APIs using HTTP methods."
            },
            {
                "difficulty": "easy",
                "question": "What is the difference between GET and POST HTTP methods?",
                "answer": "GET retrieves data from the server, is idempotent, and has data in URL. POST sends data to the server, can modify state, and has data in the body."
            },
            {
                "difficulty": "intermediate",
                "question": "Explain ACID properties in database transactions.",
                "answer": "Atomicity (all or nothing), Consistency (data integrity), Isolation (concurrent transactions don't interfere), Durability (committed changes persist)."
            },
            {
                "difficulty": "intermediate",
                "question": "What is the difference between authentication and authorization?",
                "answer": "Authentication verifies user identity (who you are), authorization determines what resources a user can access (what you can do)."
            },
            {
                "difficulty": "intermediate",
                "question": "Explain database normalization and its benefits.",
                "answer": "Normalization reduces data redundancy by organizing data into related tables. Benefits include reduced storage, improved data integrity, and easier maintenance."
            },
            {
                "difficulty": "advanced",
                "question": "How would you implement caching in a web application?",
                "answer": "Use multiple caching layers: browser cache, CDN, reverse proxy (nginx), application cache (Redis/Memcached), and database query cache. Choose based on data volatility and access patterns."
            },
            {
                "difficulty": "advanced",
                "question": "Explain microservices architecture and its trade-offs.",
                "answer": "Microservices break applications into small, independent services. Benefits: scalability, technology diversity, fault isolation. Trade-offs: complexity, network overhead, data consistency challenges."
            }
        ],

        # Full Stack Developer (Role ID: 3) - needs 8 more
        3: [
            {
                "difficulty": "easy",
                "question": "What is the difference between client-side and server-side rendering?",
                "answer": "Client-side rendering processes pages in the browser using JavaScript. Server-side rendering generates HTML on the server before sending to the client."
            },
            {
                "difficulty": "easy",
                "question": "What is JSON and why is it used in web development?",
                "answer": "JSON (JavaScript Object Notation) is a lightweight data interchange format. It's easy to read/write, language-independent, and widely used for API communication."
            },
            {
                "difficulty": "intermediate",
                "question": "How do you handle CORS in web applications?",
                "answer": "CORS (Cross-Origin Resource Sharing) is handled by setting proper headers on the server (Access-Control-Allow-Origin), using proxy servers, or JSONP for legacy support."
            },
            {
                "difficulty": "intermediate",
                "question": "Explain the MVC architecture pattern.",
                "answer": "MVC separates application into Model (data/logic), View (user interface), and Controller (handles input, coordinates between Model and View). Promotes separation of concerns."
            },
            {
                "difficulty": "intermediate",
                "question": "What are WebSockets and when would you use them?",
                "answer": "WebSockets provide full-duplex communication over a single TCP connection. Used for real-time applications like chat, gaming, live updates, and collaborative editing."
            },
            {
                "difficulty": "advanced",
                "question": "How would you optimize a web application for performance?",
                "answer": "Frontend: minify/compress assets, lazy loading, caching, CDN. Backend: database optimization, caching layers, load balancing. Network: reduce HTTP requests, use HTTP/2."
            },
            {
                "difficulty": "advanced",
                "question": "Explain database connection pooling and its benefits.",
                "answer": "Connection pooling maintains a pool of database connections that can be reused. Benefits: reduced connection overhead, better resource management, improved performance under load."
            },
            {
                "difficulty": "advanced",
                "question": "How would you implement authentication in a distributed system?",
                "answer": "Use JWT tokens for stateless authentication, implement OAuth2/OIDC for third-party auth, consider session management across services, and implement proper token refresh mechanisms."
            }
        ],

        # Data Scientist (Role ID: 4) - needs 8 more
        4: [
            {
                "difficulty": "easy",
                "question": "What is the difference between correlation and causation?",
                "answer": "Correlation indicates a statistical relationship between variables. Causation means one variable directly influences another. Correlation doesn't imply causation."
            },
            {
                "difficulty": "easy",
                "question": "What are the main types of data visualization charts?",
                "answer": "Bar charts (categorical data), line charts (trends over time), scatter plots (relationships), histograms (distributions), pie charts (proportions), heatmaps (correlations)."
            },
            {
                "difficulty": "intermediate",
                "question": "Explain the difference between Type I and Type II errors in statistical testing.",
                "answer": "Type I error (false positive): rejecting a true null hypothesis. Type II error (false negative): accepting a false null hypothesis. There's a trade-off between the two."
            },
            {
                "difficulty": "intermediate",
                "question": "What is feature selection and why is it important?",
                "answer": "Feature selection identifies the most relevant features for modeling. Benefits: reduced overfitting, improved performance, lower computational cost, better interpretability."
            },
            {
                "difficulty": "intermediate",
                "question": "Explain the concept of p-values in statistical testing.",
                "answer": "P-value is the probability of obtaining results at least as extreme as observed, assuming null hypothesis is true. Lower p-values indicate stronger evidence against null hypothesis."
            },
            {
                "difficulty": "advanced",
                "question": "How would you handle missing data in a dataset?",
                "answer": "Strategies: deletion (listwise/pairwise), imputation (mean/median/mode/KNN), advanced methods (MICE, matrix factorization), or model-based approaches. Choice depends on missingness pattern and amount."
            },
            {
                "difficulty": "advanced",
                "question": "Explain A/B testing and its statistical foundations.",
                "answer": "A/B testing compares two versions to determine which performs better. Requires proper randomization, sufficient sample size, significance testing, and consideration of multiple testing problems."
            },
            {
                "difficulty": "advanced",
                "question": "What is dimensionality reduction and when would you use it?",
                "answer": "Dimensionality reduction reduces feature count while preserving information. Methods: PCA, t-SNE, UMAP. Used for visualization, noise reduction, storage efficiency, and curse of dimensionality."
            }
        ],

        # DevOps Engineer (Role ID: 5) - needs 8 more
        5: [
            {
                "difficulty": "easy",
                "question": "What is version control and why is Git popular?",
                "answer": "Version control tracks changes to code over time. Git is popular because it's distributed, fast, has branching capabilities, and widespread adoption in the development community."
            },
            {
                "difficulty": "easy",
                "question": "What is the difference between containers and virtual machines?",
                "answer": "Containers share the OS kernel and are lightweight. VMs include a full OS and are more isolated but resource-heavy. Containers start faster and use fewer resources."
            },
            {
                "difficulty": "intermediate",
                "question": "Explain the concept of blue-green deployment.",
                "answer": "Blue-green deployment maintains two identical production environments. Traffic switches from blue (current) to green (new version) instantly, enabling zero-downtime deployments and easy rollbacks."
            },
            {
                "difficulty": "intermediate",
                "question": "What is monitoring and alerting in DevOps?",
                "answer": "Monitoring collects metrics and logs from systems. Alerting notifies teams of issues. Together they enable proactive issue resolution, performance optimization, and system reliability."
            },
            {
                "difficulty": "intermediate",
                "question": "Explain the concept of Infrastructure as Code (IaC) tools.",
                "answer": "IaC manages infrastructure through code using tools like Terraform, CloudFormation, or Ansible. Benefits: version control, reproducibility, automation, and reduced manual errors."
            },
            {
                "difficulty": "advanced",
                "question": "How would you implement a secure CI/CD pipeline?",
                "answer": "Use secret management, code scanning, dependency checks, container scanning, signed commits, least privilege access, audit logging, and security gates at each stage."
            },
            {
                "difficulty": "advanced",
                "question": "Explain service mesh architecture and its benefits.",
                "answer": "Service mesh provides communication infrastructure for microservices with features like traffic management, security, observability. Examples: Istio, Linkerd. Benefits: consistent networking, security policies, monitoring."
            },
            {
                "difficulty": "advanced",
                "question": "How would you design a disaster recovery strategy?",
                "answer": "Define RTO/RPO requirements, implement backup strategies, use multiple availability zones/regions, automate failover processes, test regularly, and maintain documentation."
            }
        ],

        # Mobile Developer (Role ID: 6) - needs 8 more
        6: [
            {
                "difficulty": "easy",
                "question": "What are the main mobile platforms and their programming languages?",
                "answer": "iOS uses Swift/Objective-C, Android uses Java/Kotlin, cross-platform options include React Native (JavaScript), Flutter (Dart), and Xamarin (C#)."
            },
            {
                "difficulty": "easy",
                "question": "What is the difference between native and hybrid mobile apps?",
                "answer": "Native apps are built for specific platforms with platform-specific languages. Hybrid apps use web technologies wrapped in native containers, enabling cross-platform development."
            },
            {
                "difficulty": "intermediate",
                "question": "Explain the mobile app lifecycle and state management.",
                "answer": "Apps transition through states: not running, background, suspended, active. Proper state management saves/restores data, handles interruptions, and manages memory efficiently."
            },
            {
                "difficulty": "intermediate",
                "question": "How do you handle offline functionality in mobile apps?",
                "answer": "Use local storage (SQLite, Core Data, Room), cache data, implement sync mechanisms, queue offline actions, and provide user feedback about connectivity status."
            },
            {
                "difficulty": "intermediate",
                "question": "What are push notifications and how do they work?",
                "answer": "Push notifications send messages to users when the app isn't active. They use platform-specific services (APNs for iOS, FCM for Android) and require user permission."
            },
            {
                "difficulty": "advanced",
                "question": "How would you optimize mobile app performance?",
                "answer": "Optimize images, use lazy loading, minimize network requests, implement efficient list rendering, manage memory carefully, use appropriate caching strategies, and profile regularly."
            },
            {
                "difficulty": "advanced",
                "question": "Explain mobile app security best practices.",
                "answer": "Use HTTPS, implement certificate pinning, encrypt local data, secure API keys, validate input, implement biometric authentication, and follow platform security guidelines."
            },
            {
                "difficulty": "advanced",
                "question": "How would you implement deep linking in a mobile application?",
                "answer": "Configure URL schemes/Universal Links, handle incoming URLs in app delegate/activity, parse parameters, navigate to appropriate screens, and ensure proper fallback handling."
            }
        ],

        # QA Engineer (Role ID: 7) - needs 8 more
        7: [
            {
                "difficulty": "easy",
                "question": "What are the different types of software testing?",
                "answer": "Functional (unit, integration, system), non-functional (performance, security, usability), manual vs automated, black-box vs white-box, regression, acceptance testing."
            },
            {
                "difficulty": "easy",
                "question": "What is a bug report and what should it contain?",
                "answer": "A bug report documents software defects. Should include: title, description, steps to reproduce, expected vs actual results, environment details, severity, and attachments."
            },
            {
                "difficulty": "intermediate",
                "question": "Explain different test design techniques.",
                "answer": "Equivalence partitioning, boundary value analysis, decision tables, state transition testing, use case testing, exploratory testing, and risk-based testing."
            },
            {
                "difficulty": "intermediate",
                "question": "What is performance testing and what metrics do you measure?",
                "answer": "Performance testing evaluates system speed, stability, and scalability. Metrics: response time, throughput, CPU/memory usage, concurrent users, error rate."
            },
            {
                "difficulty": "intermediate",
                "question": "How do you create an effective test strategy?",
                "answer": "Define scope, identify test types, determine entry/exit criteria, allocate resources, plan risk mitigation, establish metrics, and align with project requirements."
            },
            {
                "difficulty": "advanced",
                "question": "How would you implement test automation in a CI/CD pipeline?",
                "answer": "Select appropriate tools, create maintainable test scripts, implement parallel execution, integrate with build systems, generate reports, and establish feedback loops."
            },
            {
                "difficulty": "advanced",
                "question": "Explain security testing methodologies and tools.",
                "answer": "Include penetration testing, vulnerability scanning, authentication testing, authorization testing, SQL injection testing, XSS testing. Tools: OWASP ZAP, Burp Suite, Nessus."
            },
            {
                "difficulty": "advanced",
                "question": "How do you test microservices architecture?",
                "answer": "Use contract testing, service virtualization, end-to-end testing, chaos engineering, test in isolation and integration, monitor service dependencies."
            }
        ],

        # Software Architect (Role ID: 8) - needs 10 questions
        8: [
            {
                "difficulty": "easy",
                "question": "What is software architecture and why is it important?",
                "answer": "Software architecture defines the high-level structure, components, and relationships in a system. It's important for scalability, maintainability, performance, and team coordination."
            },
            {
                "difficulty": "easy",
                "question": "What are the main architectural patterns?",
                "answer": "Layered (MVC), microservices, monolithic, event-driven, service-oriented (SOA), hexagonal, clean architecture, and serverless architectures."
            },
            {
                "difficulty": "intermediate",
                "question": "Explain the difference between scalability and performance.",
                "answer": "Performance measures how fast a system responds under current load. Scalability measures how performance changes as load increases. A system can be fast but not scalable."
            },
            {
                "difficulty": "intermediate",
                "question": "What are non-functional requirements and why do they matter?",
                "answer": "Non-functional requirements specify system qualities: performance, security, scalability, reliability, usability. They're crucial for user satisfaction and system success."
            },
            {
                "difficulty": "intermediate",
                "question": "Explain the CAP theorem and its implications.",
                "answer": "CAP theorem states distributed systems can guarantee only 2 of 3: Consistency, Availability, Partition tolerance. This guides architectural decisions for distributed systems."
            },
            {
                "difficulty": "advanced",
                "question": "How would you design a system to handle 1 million concurrent users?",
                "answer": "Use load balancers, horizontal scaling, caching layers, CDNs, database sharding, microservices, async processing, monitoring, and auto-scaling mechanisms."
            },
            {
                "difficulty": "advanced",
                "question": "Explain event-driven architecture and its trade-offs.",
                "answer": "Event-driven architecture uses events to trigger and communicate between services. Benefits: loose coupling, scalability. Trade-offs: complexity, debugging difficulty, eventual consistency."
            },
            {
                "difficulty": "advanced",
                "question": "How do you make architectural decisions and document them?",
                "answer": "Use Architecture Decision Records (ADRs), consider trade-offs, evaluate alternatives, involve stakeholders, document rationale, and review decisions regularly."
            },
            {
                "difficulty": "advanced",
                "question": "What is domain-driven design and how do you apply it?",
                "answer": "DDD focuses on complex domains through collaboration between technical and domain experts. Key concepts: bounded contexts, aggregates, entities, value objects, domain services."
            },
            {
                "difficulty": "advanced",
                "question": "How would you migrate from monolith to microservices?",
                "answer": "Start with strangler fig pattern, identify bounded contexts, extract services gradually, implement proper communication patterns, ensure data consistency, and monitor throughout."
            }
        ],

        # Cloud Engineer (Role ID: 10) - needs 10 questions
        10: [
            {
                "difficulty": "easy",
                "question": "What is cloud computing and what are its main service models?",
                "answer": "Cloud computing delivers computing services over the internet. Service models: IaaS (infrastructure), PaaS (platform), SaaS (software). Deployment models: public, private, hybrid."
            },
            {
                "difficulty": "easy",
                "question": "What are the main benefits of using cloud services?",
                "answer": "Cost efficiency, scalability, flexibility, reliability, security, global reach, automatic updates, and reduced IT management overhead."
            },
            {
                "difficulty": "intermediate",
                "question": "Explain the difference between horizontal and vertical scaling in the cloud.",
                "answer": "Horizontal scaling adds more instances (scale out). Vertical scaling increases instance size (scale up). Horizontal scaling provides better fault tolerance and unlimited scaling potential."
            },
            {
                "difficulty": "intermediate",
                "question": "What is Infrastructure as Code (IaC) in cloud computing?",
                "answer": "IaC manages cloud infrastructure through machine-readable files rather than manual processes. Tools include Terraform, CloudFormation. Benefits: version control, reproducibility, automation."
            },
            {
                "difficulty": "intermediate",
                "question": "How do you implement security in cloud environments?",
                "answer": "Use shared responsibility model, implement IAM policies, network security groups, encryption at rest/transit, monitor with cloud security tools, regular audits."
            },
            {
                "difficulty": "advanced",
                "question": "How would you design a multi-region cloud architecture?",
                "answer": "Use load balancers, database replication, CDNs, disaster recovery planning, data synchronization strategies, latency optimization, and compliance considerations."
            },
            {
                "difficulty": "advanced",
                "question": "Explain cloud cost optimization strategies.",
                "answer": "Right-sizing instances, reserved instances, spot instances, auto-scaling, storage optimization, monitoring usage, eliminating waste, using cost allocation tags."
            },
            {
                "difficulty": "advanced",
                "question": "What is serverless computing and when would you use it?",
                "answer": "Serverless runs code without managing servers. Use for event-driven applications, microservices, API backends, data processing. Benefits: automatic scaling, pay-per-use, reduced ops."
            },
            {
                "difficulty": "advanced",
                "question": "How do you implement disaster recovery in the cloud?",
                "answer": "Define RTO/RPO, use multiple regions, backup strategies, database replication, automated failover, regular testing, documentation, and monitoring."
            },
            {
                "difficulty": "advanced",
                "question": "Explain container orchestration in cloud environments.",
                "answer": "Container orchestration manages containerized applications using platforms like Kubernetes, ECS, AKS. Handles deployment, scaling, networking, service discovery, and load balancing."
            }
        ],

        # Product Manager (Role ID: 11) - needs 10 questions
        11: [
            {
                "difficulty": "easy",
                "question": "What is the role of a Product Manager?",
                "answer": "Product Managers define product vision, strategy, and roadmap. They work with engineering, design, sales, and marketing to deliver products that meet customer needs and business goals."
            },
            {
                "difficulty": "easy",
                "question": "What is a user story and how do you write one?",
                "answer": "User story describes functionality from user perspective: 'As a [user], I want [goal] so that [reason]'. Includes acceptance criteria and enables team to understand user needs."
            },
            {
                "difficulty": "intermediate",
                "question": "How do you prioritize product features?",
                "answer": "Use frameworks like RICE (Reach, Impact, Confidence, Effort), MoSCoW, Kano model. Consider business value, user impact, technical feasibility, and strategic alignment."
            },
            {
                "difficulty": "intermediate",
                "question": "What metrics do you use to measure product success?",
                "answer": "User engagement, retention, conversion rates, revenue, customer satisfaction (NPS), DAU/MAU, feature adoption, time-to-value, and business KPIs."
            },
            {
                "difficulty": "intermediate",
                "question": "How do you conduct market research and competitive analysis?",
                "answer": "User interviews, surveys, analytics data, market sizing, competitor feature analysis, pricing research, industry reports, and customer feedback analysis."
            },
            {
                "difficulty": "advanced",
                "question": "How would you launch a new product in the market?",
                "answer": "Market research, MVP development, beta testing, go-to-market strategy, pricing strategy, marketing campaigns, sales enablement, metrics tracking, and iterative improvement."
            },
            {
                "difficulty": "advanced",
                "question": "How do you work with engineering teams to estimate and plan sprints?",
                "answer": "Collaborate on story pointing, understand technical constraints, break down epics into stories, participate in sprint planning, manage scope creep, and communicate trade-offs."
            },
            {
                "difficulty": "advanced",
                "question": "How would you handle conflicting stakeholder requirements?",
                "answer": "Understand underlying needs, facilitate discussions, use data to support decisions, communicate trade-offs clearly, find compromises, and align on shared goals."
            },
            {
                "difficulty": "advanced",
                "question": "Explain how you would build and manage a product roadmap.",
                "answer": "Define vision and strategy, gather input from stakeholders, prioritize initiatives, consider dependencies, communicate timeline and rationale, review regularly, adapt based on feedback."
            },
            {
                "difficulty": "advanced",
                "question": "How do you measure and improve user experience?",
                "answer": "User research, usability testing, analytics, heatmaps, A/B testing, feedback collection, journey mapping, persona development, and iterative design improvements."
            }
        ],

        # Business Analyst (Role ID: 12) - needs 10 questions
        12: [
            {
                "difficulty": "easy",
                "question": "What is the role of a Business Analyst?",
                "answer": "Business Analysts bridge business and IT by analyzing processes, gathering requirements, identifying improvements, and ensuring solutions meet business needs."
            },
            {
                "difficulty": "easy",
                "question": "What are functional and non-functional requirements?",
                "answer": "Functional requirements define what the system should do (features, functions). Non-functional requirements define how it should perform (performance, security, usability)."
            },
            {
                "difficulty": "intermediate",
                "question": "How do you gather and document business requirements?",
                "answer": "Stakeholder interviews, workshops, surveys, observation, document analysis. Document using user stories, use cases, process flows, and requirements matrices."
            },
            {
                "difficulty": "intermediate",
                "question": "What is process mapping and why is it important?",
                "answer": "Process mapping visualizes business workflows to identify inefficiencies, redundancies, and improvement opportunities. Uses flowcharts, swimlane diagrams, value stream maps."
            },
            {
                "difficulty": "intermediate",
                "question": "How do you perform stakeholder analysis?",
                "answer": "Identify all stakeholders, assess their influence and interest, understand their needs and concerns, develop engagement strategies, and manage communication effectively."
            },
            {
                "difficulty": "advanced",
                "question": "How would you conduct a cost-benefit analysis for a project?",
                "answer": "Identify all costs (development, implementation, maintenance), quantify benefits (efficiency gains, revenue increase), calculate ROI, NPV, payback period, consider risks."
            },
            {
                "difficulty": "advanced",
                "question": "Explain different techniques for requirement elicitation.",
                "answer": "Interviews, workshops, brainstorming, observation, prototyping, surveys, document analysis, focus groups, JAD sessions, and ethnographic studies."
            },
            {
                "difficulty": "advanced",
                "question": "How do you handle scope creep in projects?",
                "answer": "Clear requirements documentation, change control process, stakeholder communication, impact analysis for changes, regular reviews, and maintaining project boundaries."
            },
            {
                "difficulty": "advanced",
                "question": "How would you approach digital transformation in an organization?",
                "answer": "Assess current state, define target state, identify gaps, prioritize initiatives, consider change management, ensure stakeholder buy-in, plan implementation phases."
            },
            {
                "difficulty": "advanced",
                "question": "How do you validate and verify business requirements?",
                "answer": "Requirements reviews, prototyping, acceptance criteria definition, traceability matrices, testing scenarios, stakeholder sign-offs, and user acceptance testing."
            }
        ],

        # Cybersecurity Analyst (Role ID: 13) - needs 10 questions
        13: [
            {
                "difficulty": "easy",
                "question": "What is cybersecurity and why is it important?",
                "answer": "Cybersecurity protects digital systems, networks, and data from cyber threats. It's important to prevent data breaches, financial losses, and maintain business continuity and trust."
            },
            {
                "difficulty": "easy",
                "question": "What are the main types of cyber threats?",
                "answer": "Malware, phishing, ransomware, DDoS attacks, insider threats, social engineering, SQL injection, cross-site scripting (XSS), and advanced persistent threats (APTs)."
            },
            {
                "difficulty": "intermediate",
                "question": "Explain the CIA triad in cybersecurity.",
                "answer": "Confidentiality (protecting data from unauthorized access), Integrity (ensuring data accuracy and completeness), Availability (ensuring systems are accessible when needed)."
            },
            {
                "difficulty": "intermediate",
                "question": "What is multi-factor authentication and why is it important?",
                "answer": "MFA requires multiple verification factors (something you know/have/are). It significantly reduces security risks by adding layers beyond just passwords."
            },
            {
                "difficulty": "intermediate",
                "question": "How do you perform a security risk assessment?",
                "answer": "Identify assets, threats, and vulnerabilities. Assess likelihood and impact. Calculate risk levels. Develop mitigation strategies. Document findings and recommendations."
            },
            {
                "difficulty": "advanced",
                "question": "How would you respond to a security incident?",
                "answer": "Follow incident response plan: preparation, identification, containment, eradication, recovery, lessons learned. Preserve evidence, communicate appropriately, document everything."
            },
            {
                "difficulty": "advanced",
                "question": "Explain penetration testing and its methodologies.",
                "answer": "Pen testing simulates cyberattacks to find vulnerabilities. Methodologies: OWASP, NIST, PTES. Phases: planning, reconnaissance, scanning, exploitation, reporting."
            },
            {
                "difficulty": "advanced",
                "question": "How do you implement security in a DevOps environment?",
                "answer": "DevSecOps integrates security throughout development. Use security scanning in CI/CD, infrastructure as code, automated security testing, security training, threat modeling."
            },
            {
                "difficulty": "advanced",
                "question": "What is zero trust architecture and how do you implement it?",
                "answer": "Zero trust assumes no implicit trust, verifies every transaction. Implement through identity verification, device compliance, network segmentation, continuous monitoring."
            },
            {
                "difficulty": "advanced",
                "question": "How would you design a comprehensive security monitoring strategy?",
                "answer": "Deploy SIEM/SOAR, implement log management, use threat intelligence, establish baselines, create detection rules, automate responses, train SOC analysts."
            }
        ],

        # Database Administrator (Role ID: 14) - needs 10 questions
        14: [
            {
                "difficulty": "easy",
                "question": "What is a database and what are the main types?",
                "answer": "A database stores and organizes data. Main types: relational (SQL), NoSQL (document, key-value, column-family, graph), in-memory, and distributed databases."
            },
            {
                "difficulty": "easy",
                "question": "What is database backup and why is it important?",
                "answer": "Database backup creates copies of data for protection against loss. It's crucial for disaster recovery, business continuity, and protecting against hardware failures or corruption."
            },
            {
                "difficulty": "intermediate",
                "question": "Explain database indexing and its impact on performance.",
                "answer": "Indexes create data structures for faster data retrieval. They speed up SELECT queries but slow down INSERT/UPDATE/DELETE operations and require additional storage."
            },
            {
                "difficulty": "intermediate",
                "question": "What is database replication and what are its types?",
                "answer": "Replication copies data across multiple database servers. Types: master-slave, master-master, synchronous, asynchronous. Benefits: high availability, load distribution, disaster recovery."
            },
            {
                "difficulty": "intermediate",
                "question": "How do you monitor database performance?",
                "answer": "Monitor query execution time, resource utilization (CPU, memory, I/O), connection counts, lock waits, index usage, and storage growth using database-specific tools."
            },
            {
                "difficulty": "advanced",
                "question": "How would you optimize a slow-performing database query?",
                "answer": "Analyze execution plan, check indexes, optimize WHERE clauses, avoid SELECT *, consider query rewriting, partitioning, caching, and hardware improvements."
            },
            {
                "difficulty": "advanced",
                "question": "Explain database sharding and its implementation strategies.",
                "answer": "Sharding distributes data across multiple databases. Strategies: horizontal (by rows), vertical (by columns), range-based, hash-based. Challenges: cross-shard queries, rebalancing."
            },
            {
                "difficulty": "advanced",
                "question": "How do you implement database security?",
                "answer": "Use authentication, authorization, encryption at rest/transit, audit logging, network security, regular patching, principle of least privilege, and data masking."
            },
            {
                "difficulty": "advanced",
                "question": "How would you design a disaster recovery plan for databases?",
                "answer": "Define RPO/RTO, implement backup strategies, use replication, test recovery procedures regularly, document processes, consider geographic distribution."
            },
            {
                "difficulty": "advanced",
                "question": "Explain database transaction management and ACID properties.",
                "answer": "Transactions ensure data consistency through ACID: Atomicity (all or nothing), Consistency (valid state), Isolation (concurrent safety), Durability (persistence)."
            }
        ],

        # Financial Analyst (Role ID: 15) - needs 10 questions
        15: [
            {
                "difficulty": "easy",
                "question": "What is financial analysis and what are its main purposes?",
                "answer": "Financial analysis evaluates business performance and financial health using financial data. Purposes: investment decisions, creditworthiness, performance evaluation, strategic planning."
            },
            {
                "difficulty": "easy",
                "question": "What are the main financial statements?",
                "answer": "Income Statement (revenues and expenses), Balance Sheet (assets, liabilities, equity), Cash Flow Statement (cash inflows and outflows), Statement of Equity."
            },
            {
                "difficulty": "intermediate",
                "question": "Explain different financial ratios and their significance.",
                "answer": "Liquidity ratios (current, quick), profitability ratios (ROE, ROA), leverage ratios (debt-to-equity), efficiency ratios (inventory turnover), market ratios (P/E ratio)."
            },
            {
                "difficulty": "intermediate",
                "question": "What is DCF analysis and how is it used?",
                "answer": "Discounted Cash Flow analysis values investments by projecting future cash flows and discounting them to present value using appropriate discount rate. Used for valuation and investment decisions."
            },
            {
                "difficulty": "intermediate",
                "question": "How do you perform financial forecasting?",
                "answer": "Use historical data, identify trends, consider external factors, apply forecasting methods (time series, regression), create scenarios, validate assumptions, update regularly."
            },
            {
                "difficulty": "advanced",
                "question": "How would you build a comprehensive financial model?",
                "answer": "Start with revenue drivers, build income statement, balance sheet, cash flow statement, link statements, add scenarios, perform sensitivity analysis, document assumptions."
            },
            {
                "difficulty": "advanced",
                "question": "Explain risk assessment and management in financial analysis.",
                "answer": "Identify risks (market, credit, operational), quantify impact and probability, use risk metrics (VaR, beta), implement mitigation strategies, monitor continuously."
            },
            {
                "difficulty": "advanced",
                "question": "How do you evaluate investment opportunities?",
                "answer": "Calculate NPV, IRR, payback period, assess risks, compare alternatives, consider strategic fit, perform sensitivity analysis, make recommendations with supporting rationale."
            },
            {
                "difficulty": "advanced",
                "question": "What is portfolio theory and how do you apply it?",
                "answer": "Portfolio theory optimizes risk-return trade-offs through diversification. Apply by analyzing correlations, calculating efficient frontier, considering investor risk tolerance."
            },
            {
                "difficulty": "advanced",
                "question": "How would you conduct a merger and acquisition analysis?",
                "answer": "Evaluate strategic rationale, perform due diligence, value target company, assess synergies, analyze financing options, consider integration risks, recommend deal structure."
            }
        ],

        # Sales Representative (Role ID: 16) - needs 10 questions
        16: [
            {
                "difficulty": "easy",
                "question": "What are the key stages of the sales process?",
                "answer": "Prospecting, qualification, needs analysis, presentation, handling objections, closing, follow-up. Each stage moves prospects closer to purchase decision."
            },
            {
                "difficulty": "easy",
                "question": "What is the difference between features and benefits in selling?",
                "answer": "Features are product characteristics (what it is), benefits are value to customer (what it does for them). Effective selling focuses on benefits that solve customer problems."
            },
            {
                "difficulty": "intermediate",
                "question": "How do you qualify potential customers?",
                "answer": "Use frameworks like BANT (Budget, Authority, Need, Timeline) or MEDDIC. Assess fit, decision-making process, pain points, and purchasing timeline."
            },
            {
                "difficulty": "intermediate",
                "question": "What are different sales methodologies?",
                "answer": "Consultative selling, solution selling, challenger sale, SPIN selling, value selling. Each focuses on understanding customer needs and providing tailored solutions."
            },
            {
                "difficulty": "intermediate",
                "question": "How do you handle customer objections effectively?",
                "answer": "Listen actively, acknowledge concerns, ask clarifying questions, provide evidence-based responses, confirm resolution, continue with sales process."
            },
            {
                "difficulty": "advanced",
                "question": "How would you develop and execute a territory sales plan?",
                "answer": "Analyze territory, segment customers, set targets, prioritize accounts, create call plans, develop relationships, track metrics, adjust strategy based on results."
            },
            {
                "difficulty": "advanced",
                "question": "How do you build and maintain long-term customer relationships?",
                "answer": "Understand customer business, provide ongoing value, regular communication, account planning, cross-selling opportunities, customer success focus, trust building."
            },
            {
                "difficulty": "advanced",
                "question": "What sales metrics do you track and why?",
                "answer": "Activity metrics (calls, meetings), pipeline metrics (conversion rates, velocity), outcome metrics (revenue, deal size), customer metrics (satisfaction, retention)."
            },
            {
                "difficulty": "advanced",
                "question": "How would you approach selling to C-level executives?",
                "answer": "Research thoroughly, focus on business impact, speak their language, be concise, prepare for tough questions, demonstrate ROI, understand their priorities."
            },
            {
                "difficulty": "advanced",
                "question": "How do you manage complex sales cycles with multiple stakeholders?",
                "answer": "Map stakeholders, understand decision process, tailor messaging per stakeholder, build champions, manage timeline, coordinate team selling, maintain momentum."
            }
        ]
    }

    # Add questions for each role
    total_added = 0
    for role_id, questions in role_questions.items():
        print(f"\n📝 Adding questions for Role ID {role_id}...")

        # Check existing questions to avoid duplicates
        existing = execute_query(
            'SELECT question FROM questions WHERE role_id = ?',
            (role_id,),
            fetch=True
        )
        existing_questions = {q['question'] for q in existing}

        added_count = 0
        for q in questions:
            if q['question'] not in existing_questions:
                try:
                    execute_query(
                        'INSERT INTO questions (role_id, difficulty, question, answer) VALUES (?, ?, ?, ?)',
                        (role_id, q['difficulty'], q['question'], q['answer'])
                    )
                    added_count += 1
                    total_added += 1
                    print(f"✅ Added: [{q['difficulty']}] {q['question'][:60]}...")
                except Exception as e:
                    print(f"❌ Error adding question: {e}")
            else:
                print(f"⚠️ Skipped duplicate: {q['question'][:60]}...")

        print(f"📊 Added {added_count} new questions for Role ID {role_id}")

    print(f"\n🎉 Successfully added {total_added} questions across all roles!")

    # Final summary
    final_counts = execute_query(
        '''SELECT
               q.role_id,
               r.role_name,
               COUNT(*) as question_count,
               SUM(CASE WHEN q.difficulty = 'easy' THEN 1 ELSE 0 END) as easy_count,
               SUM(CASE WHEN q.difficulty = 'intermediate' THEN 1 ELSE 0 END) as intermediate_count,
               SUM(CASE WHEN q.difficulty = 'advanced' THEN 1 ELSE 0 END) as advanced_count
           FROM questions q
           JOIN roles r ON q.role_id = r.id
           GROUP BY q.role_id, r.role_name
           ORDER BY q.role_id''',
        fetch=True
    )

    print("\n📈 Final Question Distribution:")
    print("Role ID | Role Name              | Total | Easy | Inter | Adv")
    print("--------|------------------------|-------|------|-------|-----")
    for row in final_counts:
        print(f"{row['role_id']:7} | {row['role_name']:22} | {row['question_count']:5} | {row['easy_count']:4} | {row['intermediate_count']:5} | {row['advanced_count']:3}")

def main():
    """Main function"""
    print("🚀 Starting comprehensive question addition...")
    add_comprehensive_questions()
    print("✅ Comprehensive question addition complete!")

if __name__ == "__main__":
    main()