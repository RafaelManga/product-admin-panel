"""
Application runner script.
Run this file to start the Product Admin Panel.
"""

import sys
from pathlib import Path

# Ensure the project root is in the Python path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

# Import and run the application
from app.main import create_app

if __name__ == '__main__':
    app = create_app()
    print("=" * 50)
    print("Flask Product Admin Panel")
    print("=" * 50)
    print("Server running at: http://localhost:5000")
    print("Default admin login: admin / admin123")
    print("=" * 50)
    app.run(debug=True, host='0.0.0.0', port=5000)

