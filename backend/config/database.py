from flask_mysqldb import MySQL
import MySQLdb.cursors

mysql = MySQL()

def init_db(app):
    """Initialize MySQL database connection"""
    mysql.init_app(app)
    
    with app.app_context():
        try:
            # Test connection
            cursor = mysql.connection.cursor()
            cursor.execute("SELECT 1")
            cursor.close()
            print("✓ Database connection successful")
        except Exception as e:
            print(f"✗ Database connection failed: {e}")

def get_db_connection():
    """Get database connection"""
    return mysql.connection

def execute_query(query, params=None, fetch=False):
    """Execute a database query"""
    try:
        cursor = mysql.connection.cursor(MySQLdb.cursors.DictCursor)
        cursor.execute(query, params or ())
        
        if fetch:
            result = cursor.fetchall()
            cursor.close()
            return result
        else:
            mysql.connection.commit()
            cursor.close()
            return True
            
    except Exception as e:
        mysql.connection.rollback()
        raise e

def create_tables():
    """Create database tables if they don't exist"""
    tables = [
        """
        CREATE TABLE IF NOT EXISTS users (
            id INT AUTO_INCREMENT PRIMARY KEY,
            username VARCHAR(50) UNIQUE NOT NULL,
            email VARCHAR(100) UNIQUE NOT NULL,
            password VARCHAR(255) NOT NULL,
            first_name VARCHAR(50),
            last_name VARCHAR(50),
            phone VARCHAR(20),
            date_of_birth DATE,
            profile_picture VARCHAR(500),
            bio TEXT,
            current_position VARCHAR(100),
            experience_level ENUM('entry', 'junior', 'mid', 'senior', 'lead', 'executive') DEFAULT 'entry',
            preferred_interview_duration INT DEFAULT 5,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
        )
        """,
        """
        CREATE TABLE IF NOT EXISTS roles (
            id INT AUTO_INCREMENT PRIMARY KEY,
            role_name VARCHAR(100) UNIQUE NOT NULL,
            description TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """,
        """
        CREATE TABLE IF NOT EXISTS questions (
            id INT AUTO_INCREMENT PRIMARY KEY,
            role_id INT,
            question TEXT NOT NULL,
            answer TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (role_id) REFERENCES roles(id) ON DELETE CASCADE
        )
        """,
        """
        CREATE TABLE IF NOT EXISTS user_resumes (
            id INT AUTO_INCREMENT PRIMARY KEY,
            user_id INT,
            filename VARCHAR(255) NOT NULL,
            file_path VARCHAR(500) NOT NULL,
            extracted_text TEXT,
            skills JSON,
            experience_years INT,
            suggested_roles JSON,
            uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
        )
        """,
        """
        CREATE TABLE IF NOT EXISTS interview_sessions (
            id INT AUTO_INCREMENT PRIMARY KEY,
            user_id INT,
            role_id INT,
            duration_minutes INT DEFAULT 5,
            questions_asked JSON,
            session_id VARCHAR(36) UNIQUE,
            started_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            completed_at TIMESTAMP NULL,
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
            FOREIGN KEY (role_id) REFERENCES roles(id) ON DELETE CASCADE
        )
        """
    ]
    
    for table_sql in tables:
        try:
            execute_query(table_sql)
            print(f"✓ Table created/verified")
        except Exception as e:
            print(f"✗ Error creating table: {e}")