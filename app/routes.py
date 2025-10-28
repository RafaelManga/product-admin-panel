"""
Flask routes and request handlers.
Defines all application endpoints and view logic.
"""

from flask import render_template, request, redirect, url_for, session, flash
from app.controller import UserController, ProductController
from app.utils import (
    login_required, admin_required, validate_username, 
    validate_password, validate_product_data
)


def init_routes(app):
    """Initialize all application routes."""
    
    @app.route('/')
    def index():
        """Redirect to dashboard or login."""
        if 'user_id' in session:
            return redirect(url_for('dashboard'))
        return redirect(url_for('login'))
    
    @app.route('/login', methods=['GET', 'POST'])
    def login():
        """Login page and authentication handler."""
        if 'user_id' in session:
            return redirect(url_for('dashboard'))
        
        if request.method == 'POST':
            username = request.form.get('username', '').strip()
            password = request.form.get('password', '')
            
            if not username or not password:
                flash('Username and password are required', 'danger')
                return render_template('login.html')
            
            user = UserController.authenticate(username, password)
            if user:
                session['user_id'] = user.id
                session['username'] = user.username
                session['is_admin'] = user.is_admin
                flash(f'Welcome, {user.username}!', 'success')
                return redirect(url_for('dashboard'))
            else:
                flash('Invalid username or password', 'danger')
        
        return render_template('login.html')
    
    @app.route('/logout')
    def logout():
        """Logout handler."""
        username = session.get('username', 'User')
        session.clear()
        flash(f'Goodbye, {username}!', 'info')
        return redirect(url_for('login'))
    
    @app.route('/dashboard')
    @login_required
    def dashboard():
        """Admin dashboard page."""
        products = ProductController.get_all_products()
        total_products = len(products)
        
        # Calculate total inventory value
        total_value = sum(p.price for p in products)
        
        # Get unique categories
        categories = len(set(p.category for p in products if p.category))
        
        stats = {
            'total_products': total_products,
            'total_value': total_value,
            'categories': categories
        }
        
        return render_template('dashboard.html', stats=stats)
    
    @app.route('/products')
    @admin_required
    def products():
        """Product list page."""
        search_query = request.args.get('search', '').strip()
        
        if search_query:
            product_list = ProductController.search_products(search_query)
        else:
            product_list = ProductController.get_all_products()
        
        return render_template('products.html', products=product_list, search_query=search_query)
    
    @app.route('/products/add', methods=['GET', 'POST'])
    @admin_required
    def add_product():
        """Add product page and handler."""
        if request.method == 'POST':
            name = request.form.get('name', '').strip()
            description = request.form.get('description', '').strip()
            price = request.form.get('price', '0')
            category = request.form.get('category', '').strip()
            
            is_valid, error_msg = validate_product_data(name, price, description, category)
            
            if not is_valid:
                flash(error_msg, 'danger')
                return render_template('form.html', product=None, action='add')
            
            product = ProductController.create_product(name, description, price, category)
            if product:
                flash(f'Product "{name}" added successfully!', 'success')
                return redirect(url_for('products'))
            else:
                flash('Failed to add product', 'danger')
        
        return render_template('form.html', product=None, action='add')
    
    @app.route('/products/edit/<int:product_id>', methods=['GET', 'POST'])
    @admin_required
    def edit_product(product_id):
        """Edit product page and handler."""
        product = ProductController.get_product_by_id(product_id)
        
        if not product:
            flash('Product not found', 'danger')
            return redirect(url_for('products'))
        
        if request.method == 'POST':
            name = request.form.get('name', '').strip()
            description = request.form.get('description', '').strip()
            price = request.form.get('price', '0')
            category = request.form.get('category', '').strip()
            
            is_valid, error_msg = validate_product_data(name, price, description, category)
            
            if not is_valid:
                flash(error_msg, 'danger')
                return render_template('form.html', product=product, action='edit')
            
            success = ProductController.update_product(
                product_id, name, description, price, category
            )
            if success:
                flash(f'Product "{name}" updated successfully!', 'success')
                return redirect(url_for('products'))
            else:
                flash('Failed to update product', 'danger')
        
        return render_template('form.html', product=product, action='edit')
    
    @app.route('/products/delete/<int:product_id>', methods=['POST'])
    @admin_required
    def delete_product(product_id):
        """Delete product handler."""
        product = ProductController.get_product_by_id(product_id)
        
        if not product:
            flash('Product not found', 'danger')
            return redirect(url_for('products'))
        
        success = ProductController.delete_product(product_id)
        if success:
            flash(f'Product "{product.name}" deleted successfully!', 'success')
        else:
            flash('Failed to delete product', 'danger')
        
        return redirect(url_for('products'))

