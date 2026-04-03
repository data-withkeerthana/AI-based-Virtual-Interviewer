"""
Windows-compatible Flask application runner
"""
import os
import sys
from waitress import serve
from backend.app import create_app

def main():
    """Main function to run the Flask app on Windows"""

    # Set environment variables for Windows
    os.environ.setdefault('FLASK_ENV', 'development')
    os.environ.setdefault('FLASK_DEBUG', '1')

    # Create Flask app
    app = create_app()

    # Configure for Windows
    app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'your-secret-key-here-change-in-production')

    # Initialize database
    from backend.config.database_sqlite import init_db
    try:
        init_db()
        print("✓ Database initialized successfully")
    except Exception as e:
        print(f"✗ Database initialization failed: {e}")
        sys.exit(1)

    # Create uploads directory if it doesn't exist
    uploads_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'uploads')
    os.makedirs(uploads_dir, exist_ok=True)
    print(f"✓ Uploads directory ready: {uploads_dir}")

    # Create recordings directory if it doesn't exist
    recordings_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'recordings')
    os.makedirs(recordings_dir, exist_ok=True)
    print(f"✓ Recordings directory ready: {recordings_dir}")

    # Run the application
    host = '127.0.0.1'
    port = 5002

    print(f"\n🚀 Starting Interview Tool on Windows...")
    print(f"📍 Server running at: http://{host}:{port}")
    print(f"💾 Database location: {os.path.abspath('interview_tool.db')}")
    print(f"📁 Upload folder: {uploads_dir}")
    print(f"🎥 Recordings folder: {recordings_dir}")
    print("\n✨ Application ready! Press Ctrl+C to stop.\n")

    try:
        # Use waitress for Windows (better than Flask dev server)
        serve(app, host=host, port=port, threads=6)
    except KeyboardInterrupt:
        print("\n\n👋 Shutting down gracefully...")
    except Exception as e:
        print(f"❌ Error starting server: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()