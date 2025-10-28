"""
Setup script for Product Admin Panel.
Quick installation and initialization helper.
"""

import subprocess
import sys
import os


def main():
    """Setup and initialize the Product Admin Panel."""
    print("=" * 60)
    print("Product Admin Panel - Setup")
    print("=" * 60)
    print()
    
    # Check Python version
    if sys.version_info < (3, 8):
        print("Error: Python 3.8 or higher is required")
        sys.exit(1)
    
    print(f"✓ Python {sys.version_info.major}.{sys.version_info.minor} detected")
    print()
    
    # Install dependencies
    print("Installing dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✓ Dependencies installed successfully")
    except subprocess.CalledProcessError:
        print("✗ Failed to install dependencies")
        sys.exit(1)
    
    print()
    
    # Initialize database
    print("Initializing database...")
    try:
        from app.database import init_database
        init_database()
        print("✓ Database initialized successfully")
    except Exception as e:
        print(f"✗ Failed to initialize database: {e}")
        sys.exit(1)
    
    print()
    
    # Create default admin user
    print("Creating default admin user...")
    try:
        from app.controller import UserController
        admin = UserController.get_user_by_username('admin')
        if not admin:
            UserController.create_user('admin', 'admin123', is_admin=True)
            print("✓ Default admin user created")
            print("  Username: admin")
            print("  Password: admin123")
        else:
            print("✓ Admin user already exists")
    except Exception as e:
        print(f"✗ Failed to create admin user: {e}")
        sys.exit(1)
    
    print()
    print("=" * 60)
    print("Setup completed successfully!")
    print("=" * 60)
    print()
    print("To start the application, run:")
    print("  python app/main.py")
    print()
    print("Then open your browser to: http://localhost:5000")
    print("=" * 60)


if __name__ == "__main__":
    main()

