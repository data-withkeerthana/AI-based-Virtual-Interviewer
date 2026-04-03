#!/usr/bin/env python3
"""
Simple Flask application runner for Interview Tool
Alternative to run.py if import issues occur
"""

import os
import sys

def main():
    """Simple runner that changes directory and imports directly"""

    # Change to the backend directory to avoid import conflicts
    original_dir = os.getcwd()
    backend_dir = os.path.join(original_dir, 'backend')

    if not os.path.exists(backend_dir):
        print(f"❌ Backend directory not found: {backend_dir}")
        return

    print("🚀 Starting Interview Tool (Simple Mode)...")
    print(f"📁 Changing to backend directory: {backend_dir}")

    try:
        # Change to backend directory
        os.chdir(backend_dir)

        # Add current directory to Python path
        sys.path.insert(0, '.')

        # Import and create app
        from app import create_app
        app = create_app()

        # Configure app
        app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret-key')

        # Initialize database
        print("📊 Initializing database...")
        try:
            from config.database_sqlite import init_db
            init_db()
            print("✓ Database initialized")
        except Exception as e:
            print(f"⚠️  Database init warning: {e}")

        # Create directories
        uploads_dir = os.path.join(original_dir, 'uploads')
        recordings_dir = os.path.join(original_dir, 'recordings')
        os.makedirs(uploads_dir, exist_ok=True)
        os.makedirs(recordings_dir, exist_ok=True)

        # Server configuration
        host = '127.0.0.1'
        port = 5002

        print(f"\n📍 Server running at: http://{host}:{port}")
        print(f"💾 Database: {os.path.join(original_dir, 'interview_tool.db')}")
        print("\n✨ Press Ctrl+C to stop\n")

        # Run Flask development server
        app.run(host=host, port=port, debug=True, threaded=True)

    except KeyboardInterrupt:
        print("\n👋 Stopped by user")
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
    finally:
        # Change back to original directory
        os.chdir(original_dir)

if __name__ == '__main__':
    main()