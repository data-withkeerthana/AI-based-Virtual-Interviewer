#!/usr/bin/env python3
"""
Script to add comprehensive Machine Learning questions to the database
"""

import os
import sys

# Add backend to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from config.database_sqlite import execute_query

def add_ml_questions():
    """Add comprehensive Machine Learning questions to the database"""

    print("🤖 Adding comprehensive Machine Learning questions to database...")

    # Get Machine Learning Engineer role ID
    ml_role = execute_query(
        'SELECT id FROM roles WHERE role_name = "Machine Learning Engineer"',
        fetch=True
    )

    if not ml_role:
        print("❌ Machine Learning Engineer role not found")
        return

    role_id = ml_role[0]['id']
    print(f"✅ Found Machine Learning Engineer role with ID: {role_id}")

    # Comprehensive Machine Learning questions
    ml_questions = [
        # Easy Level Questions (Foundation Knowledge)
        {
            "difficulty": "easy",
            "question": "What is the difference between artificial intelligence, machine learning, and deep learning?",
            "answer": "AI is the broader concept of machines mimicking human intelligence. Machine Learning is a subset of AI where algorithms learn patterns from data. Deep Learning is a subset of ML using neural networks with multiple layers to model complex patterns."
        },
        {
            "difficulty": "easy",
            "question": "Explain the difference between classification and regression problems.",
            "answer": "Classification predicts discrete categories or classes (spam vs. not spam, dog vs. cat). Regression predicts continuous numerical values (house prices, temperature). Classification outputs probabilities or labels, regression outputs numerical values."
        },
        {
            "difficulty": "easy",
            "question": "What is training data and how is it used?",
            "answer": "Training data is the dataset used to teach a machine learning model. It contains input features and known correct outputs (labels). The algorithm learns patterns from this data to make predictions on new, unseen data."
        },
        {
            "difficulty": "easy",
            "question": "What is the purpose of splitting data into training and testing sets?",
            "answer": "Data splitting prevents overfitting and provides unbiased evaluation. Training set teaches the model, testing set evaluates performance on unseen data. This ensures the model generalizes well beyond the training examples."
        },
        {
            "difficulty": "easy",
            "question": "What are features in machine learning?",
            "answer": "Features are individual measurable properties or characteristics of observed phenomena. They are the input variables used by algorithms to make predictions. Good feature selection is crucial for model performance."
        },

        # Intermediate Level Questions (Applied Knowledge)
        {
            "difficulty": "intermediate",
            "question": "Explain different types of machine learning: supervised, unsupervised, and reinforcement learning.",
            "answer": "Supervised learning uses labeled data for prediction (classification/regression). Unsupervised learning finds hidden patterns in unlabeled data (clustering/dimensionality reduction). Reinforcement learning learns through interaction with environment using rewards and penalties."
        },
        {
            "difficulty": "intermediate",
            "question": "What is feature engineering and why is it important?",
            "answer": "Feature engineering involves creating, transforming, and selecting features to improve model performance. Techniques include normalization, encoding categorical variables, creating interaction terms, polynomial features, and dimensionality reduction. Good features are often more important than complex algorithms."
        },
        {
            "difficulty": "intermediate",
            "question": "Describe common evaluation metrics for classification models.",
            "answer": "Accuracy measures overall correctness. Precision is true positives / (true positives + false positives). Recall is true positives / (true positives + false negatives). F1-score balances precision and recall. ROC-AUC measures classifier performance across thresholds."
        },
        {
            "difficulty": "intermediate",
            "question": "What is ensemble learning and what are its benefits?",
            "answer": "Ensemble learning combines multiple models to improve performance. Methods include bagging (Random Forest), boosting (AdaBoost, XGBoost), and voting. Benefits: reduced variance, improved accuracy, better generalization, and increased robustness to outliers."
        },
        {
            "difficulty": "intermediate",
            "question": "Explain the curse of dimensionality and its impact on ML.",
            "answer": "The curse of dimensionality refers to problems that arise when working with high-dimensional data. Issues include: sparse data, increased computational complexity, difficulty visualizing data, and reduced effectiveness of distance-based algorithms. Solutions include dimensionality reduction and feature selection."
        },
        {
            "difficulty": "intermediate",
            "question": "What is the difference between bagging and boosting?",
            "answer": "Bagging trains multiple models in parallel on different subsets of data, then averages predictions (reduces variance). Boosting trains models sequentially, each correcting errors of previous models (reduces bias). Examples: Random Forest (bagging), AdaBoost/XGBoost (boosting)."
        },

        # Advanced Level Questions (Expert Knowledge)
        {
            "difficulty": "advanced",
            "question": "Explain different optimization algorithms used in machine learning.",
            "answer": "Gradient Descent updates parameters in direction of steepest descent. SGD uses mini-batches for efficiency. Adam adapts learning rates per parameter using momentum and RMSprop. AdaGrad adapts learning rates based on historical gradients. Each has trade-offs in convergence speed and stability."
        },
        {
            "difficulty": "advanced",
            "question": "What are the challenges in deploying machine learning models to production?",
            "answer": "Challenges include: model versioning and rollback, handling data drift, ensuring scalability and latency requirements, monitoring model performance, A/B testing, managing dependencies, security considerations, and maintaining reproducibility across environments."
        },
        {
            "difficulty": "advanced",
            "question": "Explain the bias-variance decomposition and its implications.",
            "answer": "Bias is error from overly simplistic assumptions (underfitting). Variance is error from sensitivity to small fluctuations (overfitting). Total error = bias² + variance + irreducible error. Goal is to minimize total error by balancing bias-variance trade-off through model complexity tuning."
        },
        {
            "difficulty": "advanced",
            "question": "How do you handle imbalanced datasets in classification problems?",
            "answer": "Techniques include: resampling (SMOTE, undersampling), cost-sensitive learning, ensemble methods, different evaluation metrics (F1, ROC-AUC), threshold tuning, and anomaly detection approaches. Choice depends on domain requirements and computational constraints."
        },
        {
            "difficulty": "advanced",
            "question": "What is transfer learning and when would you use it?",
            "answer": "Transfer learning leverages pre-trained models on similar tasks to improve performance on new tasks with limited data. Common in deep learning with models like ResNet, BERT. Benefits: faster training, better performance with small datasets, reduced computational requirements."
        },
        {
            "difficulty": "advanced",
            "question": "Explain hyperparameter tuning techniques and their trade-offs.",
            "answer": "Grid search exhaustively tests parameter combinations (slow but thorough). Random search samples randomly (more efficient). Bayesian optimization uses probabilistic models to guide search. Hyperband uses early stopping. Trade-offs involve computational cost vs. finding optimal parameters."
        },
        {
            "difficulty": "advanced",
            "question": "What is model interpretability and why is it important?",
            "answer": "Model interpretability explains how models make decisions. Importance: regulatory compliance, debugging, trust, fairness auditing. Techniques include LIME, SHAP, feature importance, attention mechanisms, and inherently interpretable models like decision trees."
        },
        {
            "difficulty": "advanced",
            "question": "How do you detect and handle data drift in production ML systems?",
            "answer": "Data drift occurs when input data distribution changes over time. Detection: statistical tests (KS test), monitoring feature distributions, performance degradation tracking. Solutions: model retraining, online learning, ensemble methods, drift-aware algorithms."
        }
    ]

    # Check existing questions to avoid duplicates
    existing = execute_query(
        'SELECT question FROM questions WHERE role_id = ?',
        (role_id,),
        fetch=True
    )
    existing_questions = {q['question'] for q in existing}

    # Insert new questions
    added_count = 0
    for q in ml_questions:
        if q['question'] not in existing_questions:
            try:
                execute_query(
                    'INSERT INTO questions (role_id, difficulty, question, answer) VALUES (?, ?, ?, ?)',
                    (role_id, q['difficulty'], q['question'], q['answer'])
                )
                added_count += 1
                print(f"✅ Added: [{q['difficulty']}] {q['question'][:60]}...")
            except Exception as e:
                print(f"❌ Error adding question: {e}")
        else:
            print(f"⚠️ Skipped duplicate: {q['question'][:60]}...")

    print(f"\n📊 Successfully added {added_count} new Machine Learning questions")

    # Verify final count
    final_count = execute_query(
        'SELECT COUNT(*) as count FROM questions WHERE role_id = ?',
        (role_id,),
        fetch=True
    )[0]['count']

    difficulty_counts = execute_query(
        '''SELECT difficulty, COUNT(*) as count
           FROM questions WHERE role_id = ?
           GROUP BY difficulty
           ORDER BY CASE difficulty
               WHEN 'easy' THEN 1
               WHEN 'intermediate' THEN 2
               WHEN 'advanced' THEN 3
           END''',
        (role_id,),
        fetch=True
    )

    print(f"\n📈 Total Machine Learning questions: {final_count}")
    print("📊 Questions by difficulty:")
    for dc in difficulty_counts:
        print(f"   {dc['difficulty'].capitalize()}: {dc['count']} questions")

def main():
    """Main function"""
    print("🚀 Starting Machine Learning questions enhancement...")
    add_ml_questions()
    print("✅ Machine Learning questions enhancement complete!")

if __name__ == "__main__":
    main()