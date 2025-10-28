"""
Business logic controller.
Handles database operations for users and products.
"""

from app.database import get_connection
from app.models import User, Product
from app.utils import hash_password, check_password
from datetime import datetime


class UserController:
    """Controller for user-related operations."""
    
    @staticmethod
    def create_user(username, password, is_admin=False):
        """
        Create a new user.
        
        Args:
            username (str): Username
            password (str): Plain text password
            is_admin (bool): Admin flag
        
        Returns:
            User: Created user or None if failed
        """
        try:
            hashed_pw = hash_password(password)
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO users (username, password, is_admin) VALUES (?, ?, ?)",
                (username, hashed_pw, 1 if is_admin else 0)
            )
            conn.commit()
            user_id = cursor.lastrowid
            conn.close()
            return User(id=user_id, username=username, is_admin=is_admin)
        except Exception as e:
            print(f"Error creating user: {e}")
            return None
    
    @staticmethod
    def get_user_by_username(username):
        """
        Get user by username.
        
        Args:
            username (str): Username
        
        Returns:
            User: User object or None if not found
        """
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE username = ?", (username,))
        row = cursor.fetchone()
        conn.close()
        return User.from_row(row)
    
    @staticmethod
    def get_user_by_id(user_id):
        """
        Get user by ID.
        
        Args:
            user_id (int): User ID
        
        Returns:
            User: User object or None if not found
        """
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
        row = cursor.fetchone()
        conn.close()
        return User.from_row(row)
    
    @staticmethod
    def authenticate(username, password):
        """
        Authenticate user with username and password.
        
        Args:
            username (str): Username
            password (str): Plain text password
        
        Returns:
            User: User object if authenticated, None otherwise
        """
        user = UserController.get_user_by_username(username)
        if user and check_password(password, user.password):
            return user
        return None


class ProductController:
    """Controller for product-related operations."""
    
    @staticmethod
    def create_product(name, description, price, category):
        """
        Create a new product.
        
        Args:
            name (str): Product name
            description (str): Product description
            price (float): Product price
            category (str): Product category
        
        Returns:
            Product: Created product or None if failed
        """
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute(
                """INSERT INTO products (name, description, price, category) 
                   VALUES (?, ?, ?, ?)""",
                (name, description, float(price), category)
            )
            conn.commit()
            product_id = cursor.lastrowid
            conn.close()
            return Product(
                id=product_id,
                name=name,
                description=description,
                price=float(price),
                category=category
            )
        except Exception as e:
            print(f"Error creating product: {e}")
            return None
    
    @staticmethod
    def get_all_products():
        """
        Get all products.
        
        Returns:
            list: List of Product objects
        """
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM products ORDER BY created_at DESC")
        rows = cursor.fetchall()
        conn.close()
        return [Product.from_row(row) for row in rows]
    
    @staticmethod
    def get_product_by_id(product_id):
        """
        Get product by ID.
        
        Args:
            product_id (int): Product ID
        
        Returns:
            Product: Product object or None if not found
        """
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM products WHERE id = ?", (product_id,))
        row = cursor.fetchone()
        conn.close()
        return Product.from_row(row)
    
    @staticmethod
    def update_product(product_id, name, description, price, category):
        """
        Update an existing product.
        
        Args:
            product_id (int): Product ID
            name (str): Product name
            description (str): Product description
            price (float): Product price
            category (str): Product category
        
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute(
                """UPDATE products 
                   SET name = ?, description = ?, price = ?, category = ?, 
                       updated_at = CURRENT_TIMESTAMP
                   WHERE id = ?""",
                (name, description, float(price), category, product_id)
            )
            conn.commit()
            success = cursor.rowcount > 0
            conn.close()
            return success
        except Exception as e:
            print(f"Error updating product: {e}")
            return False
    
    @staticmethod
    def delete_product(product_id):
        """
        Delete a product.
        
        Args:
            product_id (int): Product ID
        
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("DELETE FROM products WHERE id = ?", (product_id,))
            conn.commit()
            success = cursor.rowcount > 0
            conn.close()
            return success
        except Exception as e:
            print(f"Error deleting product: {e}")
            return False
    
    @staticmethod
    def search_products(query):
        """
        Search products by name or category.
        
        Args:
            query (str): Search query
        
        Returns:
            list: List of matching Product objects
        """
        conn = get_connection()
        cursor = conn.cursor()
        search_term = f"%{query}%"
        cursor.execute(
            """SELECT * FROM products 
               WHERE name LIKE ? OR category LIKE ? 
               ORDER BY created_at DESC""",
            (search_term, search_term)
        )
        rows = cursor.fetchall()
        conn.close()
        return [Product.from_row(row) for row in rows]

