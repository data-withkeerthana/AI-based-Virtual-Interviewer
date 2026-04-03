#!/usr/bin/env python3
"""
Simplified Flask application for Interview Tool using SQLite
"""

from flask import Flask, request, jsonify, render_template, session, redirect, url_for
from flask_cors import CORS
from werkzeug.security import generate_password_hash, check_password_hash
import os
import sys
import json
import sqlite3
from contextlib import contextmanager

# Add backend to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

app = Flask(__name__, 
            template_folder='frontend/templates',
            static_folder='frontend/static')

# Configuration
app.config['SECRET_KEY'] = 'dev-secret-key-change-in-production'
app.config['UPLOAD_FOLDER'] = 'uploads'

# Enable CORS
CORS(app)

# Database setup
DATABASE_PATH = 'interview_tool.db'

@contextmanager
def get_db_connection():
    """Get database connection context manager"""
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
    finally:
        conn.close()

def execute_query(query, params=None, fetch=False):
    """Execute a database query"""
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(query, params or ())
            
            if fetch:
                result = cursor.fetchall()
                return [dict(row) for row in result]
            else:
                conn.commit()
                return True
                
    except Exception as e:
        raise e

def create_tables():
    """Create database tables if they don't exist"""
    tables = [
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """,
        """
        CREATE TABLE IF NOT EXISTS roles (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            role_name TEXT UNIQUE NOT NULL,
            description TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """,
        """
        CREATE TABLE IF NOT EXISTS questions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            role_id INTEGER,
            difficulty TEXT CHECK(difficulty IN ('easy','intermediate','advanced')) NOT NULL,
            question TEXT NOT NULL,
            answer TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (role_id) REFERENCES roles(id)
        )
        """
    ]
    
    for table_sql in tables:
        try:
            execute_query(table_sql)
        except Exception as e:
            print(f"Error creating table: {e}")

# Initialize database
create_tables()

# Routes
@app.route('/')
def index():
    """Main login page"""
    return render_template('login.html')

@app.route('/signup')
def signup_page():
    """Signup page"""
    return render_template('signup.html')

@app.route('/api/auth/signup', methods=['POST'])
def signup():
    """User registration endpoint"""
    try:
        data = request.get_json()
        
        if not data.get('username') or not data.get('email') or not data.get('password'):
            return jsonify({'error': 'Username, email, and password are required'}), 400
        
        username = data['username'].strip()
        email = data['email'].strip().lower()
        password = data['password']
        
        # Check if user already exists
        existing_user = execute_query(
            "SELECT id FROM users WHERE email = ? OR username = ?",
            (email, username),
            fetch=True
        )
        
        if existing_user:
            return jsonify({'error': 'User with this email or username already exists'}), 409
        
        # Hash password
        password_hash = generate_password_hash(password)
        
        # Create user
        execute_query(
            "INSERT INTO users (username, email, password) VALUES (?, ?, ?)",
            (username, email, password_hash)
        )
        
        return jsonify({
            'message': 'User created successfully',
            'user': {'username': username, 'email': email}
        }), 201
        
    except Exception as e:
        return jsonify({'error': 'Registration failed', 'details': str(e)}), 500

@app.route('/api/auth/login', methods=['POST'])
def login():
    """User login endpoint"""
    try:
        data = request.get_json()
        
        if not data.get('email') or not data.get('password'):
            return jsonify({'error': 'Email and password are required'}), 400
        
        email = data['email'].strip().lower()
        password = data['password']
        
        # Find user
        user = execute_query(
            "SELECT id, username, email, password FROM users WHERE email = ?",
            (email,),
            fetch=True
        )
        
        if not user or len(user) == 0:
            return jsonify({'error': 'Invalid email or password'}), 401
        
        user = user[0]
        
        # Check password
        if not check_password_hash(user['password'], password):
            return jsonify({'error': 'Invalid email or password'}), 401
        
        # Create session
        session['user_id'] = user['id']
        session['username'] = user['username']
        session['email'] = user['email']
        
        return jsonify({
            'message': 'Login successful',
            'user': {
                'id': user['id'],
                'username': user['username'],
                'email': user['email']
            }
        }), 200
        
    except Exception as e:
        return jsonify({'error': 'Login failed', 'details': str(e)}), 500

@app.route('/api/auth/logout', methods=['POST'])
def logout():
    """User logout endpoint"""
    try:
        session.clear()
        return jsonify({'message': 'Logout successful'}), 200
    except Exception as e:
        return jsonify({'error': 'Logout failed', 'details': str(e)}), 500

@app.route('/api/auth/profile', methods=['GET'])
def get_profile():
    """Get user profile"""
    try:
        if 'user_id' not in session:
            return jsonify({'error': 'Not authenticated'}), 401
        
        user = execute_query(
            "SELECT id, username, email FROM users WHERE id = ?",
            (session['user_id'],),
            fetch=True
        )
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        return jsonify({'user': user[0]}), 200
        
    except Exception as e:
        return jsonify({'error': 'Failed to get profile', 'details': str(e)}), 500

@app.route('/dashboard')
def dashboard():
    """Dashboard page"""
    if 'user_id' not in session:
        return redirect(url_for('index'))
    
    return render_template('dashboard.html')

@app.route('/api/test')
def test_api():
    """Test API endpoint"""
    return jsonify({
        'message': 'API is working!',
        'database_connected': True,
        'user_logged_in': 'user_id' in session
    })

# Populate sample data
def populate_sample_data():
    """Add some sample roles and questions"""
    try:
        # Add sample roles
        roles = [
            ("Frontend Developer", "Develops user interfaces and client-side applications"),
            ("Backend Developer", "Develops server-side logic and APIs"),
            ("Full Stack Developer", "Works on both frontend and backend development"),
            ("Data Scientist", "Analyzes data and builds predictive models")
        ]
        
        for role_name, description in roles:
            existing = execute_query(
                "SELECT id FROM roles WHERE role_name = ?",
                (role_name,),
                fetch=True
            )
            
            if not existing:
                execute_query(
                    "INSERT INTO roles (role_name, description) VALUES (?, ?)",
                    (role_name, description)
                )
        
        # Add sample questions
        sample_questions = [
            (1, "easy", "What is HTML?", "HTML (HyperText Markup Language) is the standard markup language for creating web pages."),
            (1, "intermediate", "Explain the difference between var, let, and const in JavaScript.", "var has function scope, let has block scope, and const has block scope but cannot be reassigned."),
            (2, "easy", "What is an API?", "API (Application Programming Interface) is a set of protocols and tools for building software applications."),
            (2, "intermediate", "What is REST?", "REST (Representational State Transfer) is an architectural style for designing networked applications.")
        ]
        
        for role_id, difficulty, question, answer in sample_questions:
            existing = execute_query(
                "SELECT id FROM questions WHERE role_id = ? AND question = ?",
                (role_id, question),
                fetch=True
            )
            
            if not existing:
                execute_query(
                    "INSERT INTO questions (role_id, difficulty, question, answer) VALUES (?, ?, ?, ?)",
                    (role_id, difficulty, question, answer)
                )
        
        print("✓ Sample data populated")
        
    except Exception as e:
        print(f"Error populating sample data: {e}")

if __name__ == '__main__':
    # Populate sample data
    populate_sample_data()
    
    print("🚀 Starting Interview Tool application...")
    print("📍 Access the application at: http://localhost:5002")
    print("📊 Test API at: http://localhost:5002/api/test")
    
    app.run(debug=True, host='127.0.0.1', port=5002)