"""
Data models for User and Product entities.
Provides classes to represent database records.
"""

from datetime import datetime


class User:
    """User model representing authenticated users."""
    
    def __init__(self, id=None, username=None, password=None, is_admin=False, created_at=None):
        self.id = id
        self.username = username
        self.password = password
        self.is_admin = is_admin
        self.created_at = created_at or datetime.now()
    
    @staticmethod
    def from_row(row):
        """Create a User instance from a database row."""
        if row is None:
            return None
        return User(
            id=row['id'],
            username=row['username'],
            password=row['password'],
            is_admin=bool(row['is_admin']),
            created_at=row['created_at']
        )
    
    def to_dict(self):
        """Convert User instance to dictionary."""
        return {
            'id': self.id,
            'username': self.username,
            'is_admin': self.is_admin,
            'created_at': str(self.created_at)
        }


class Product:
    """Product model representing items in the inventory."""
    
    def __init__(self, id=None, name=None, description=None, price=0.0, 
                 category=None, created_at=None, updated_at=None):
        self.id = id
        self.name = name
        self.description = description
        self.price = price
        self.category = category
        self.created_at = created_at or datetime.now()
        self.updated_at = updated_at or datetime.now()
    
    @staticmethod
    def from_row(row):
        """Create a Product instance from a database row."""
        if row is None:
            return None
        return Product(
            id=row['id'],
            name=row['name'],
            description=row['description'],
            price=row['price'],
            category=row['category'],
            created_at=row['created_at'],
            updated_at=row['updated_at']
        )
    
    def to_dict(self):
        """Convert Product instance to dictionary."""
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'price': self.price,
            'category': self.category,
            'created_at': str(self.created_at),
            'updated_at': str(self.updated_at)
        }

