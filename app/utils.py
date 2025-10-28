"""
Utility functions and helpers.
Includes password hashing, validation, and authentication helpers.
"""

import bcrypt
import re
from functools import wraps
from flask import session, redirect, url_for, flash


def hash_password(password):
    """
    Hash a password using bcrypt.
    
    Args:
        password (str): Plain text password
    
    Returns:
        str: Hashed password
    """
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
    return hashed.decode('utf-8')


def check_password(password, hashed):
    """
    Verify a password against its hash.
    
    Args:
        password (str): Plain text password
        hashed (str): Hashed password
    
    Returns:
        bool: True if password matches, False otherwise
    """
    return bcrypt.checkpw(password.encode('utf-8'), hashed.encode('utf-8'))


def validate_username(username):
    """
    Validate username format.
    Username must be 3-20 characters, alphanumeric and underscores only.
    
    Args:
        username (str): Username to validate
    
    Returns:
        bool: True if valid, False otherwise
    """
    if not username or len(username) < 3 or len(username) > 20:
        return False
    return re.match(r'^[a-zA-Z0-9_]+$', username) is not None


def validate_password(password):
    """
    Validate password strength.
    Password must be at least 6 characters.
    
    Args:
        password (str): Password to validate
    
    Returns:
        bool: True if valid, False otherwise
    """
    return password and len(password) >= 6


def validate_product_data(name, price, description=None, category=None):
    """
    Validate product data.
    
    Args:
        name (str): Product name
        price (float): Product price
        description (str, optional): Product description
        category (str, optional): Product category
    
    Returns:
        tuple: (bool, str) - (is_valid, error_message)
    """
    if not name or len(name.strip()) == 0:
        return False, "Product name is required"
    
    if len(name) > 100:
        return False, "Product name must be less than 100 characters"
    
    try:
        price_float = float(price)
        if price_float < 0:
            return False, "Price must be a positive number"
    except (ValueError, TypeError):
        return False, "Invalid price format"
    
    if description and len(description) > 500:
        return False, "Description must be less than 500 characters"
    
    if category and len(category) > 50:
        return False, "Category must be less than 50 characters"
    
    return True, ""


def login_required(f):
    """
    Decorator to require authentication for routes.
    Redirects to login page if user is not authenticated.
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash('Please log in to access this page', 'warning')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function


def admin_required(f):
    """
    Decorator to require admin privileges for routes.
    Redirects to login if not authenticated or not admin.
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash('Please log in to access this page', 'warning')
            return redirect(url_for('login'))
        if not session.get('is_admin', False):
            flash('Admin privileges required', 'danger')
            return redirect(url_for('dashboard'))
        return f(*args, **kwargs)
    return decorated_function

