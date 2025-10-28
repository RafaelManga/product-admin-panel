"""
Flask application entry point.
Initializes and configures the Flask application.
"""

from flask import Flask
import os
import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from app.database import init_database
from app.routes import init_routes
from app.controller import UserController


def create_app():
    """Create and configure the Flask application."""
    app = Flask(__name__)
    
    # Secret key for session management
    app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')
    
    # Initialize database
    init_database()
    
    # Create default admin user if no users exist
    admin = UserController.get_user_by_username('admin')
    if not admin:
        print("Creating default admin user...")
        UserController.create_user('admin', 'admin123', is_admin=True)
        print("Default admin created: username='admin', password='admin123'")
        print("Please change the password after first login!")
    
    # Initialize routes
    init_routes(app)
    
    return app


if __name__ == '__main__':
    app = create_app()
    print("=" * 50)
    print("Flask Product Admin Panel")
    print("=" * 50)
    print("Server running at: http://localhost:5000")
    print("Default admin login: admin / admin123")
    print("=" * 50)
    app.run(debug=True, host='0.0.0.0', port=5000)

