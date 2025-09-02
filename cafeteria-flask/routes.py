from flask import render_template, redirect, url_for, request, flash, session
from flask_login import login_user, logout_user, login_required, current_user
from app import app, db, login_manager
from models import User, Product, Order, OrderItem
from werkzeug.security import generate_password_hash, check_password_hash
from sqlalchemy import or_

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

@app.route('/')
def home():
    products = Product.query.all()
    return render_template('home.html', products=products)

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        
        # Check if username already exists
        existing_user = User.query.filter_by(username=username).first()
        if existing_user:
            flash('اسم المستخدم موجود بالفعل!')
            return redirect(url_for('register'))
        
        # Check if email already exists
        existing_email = User.query.filter_by(email=email).first()
        if existing_email:
            flash('البريد الإلكتروني موجود بالفعل!')
            return redirect(url_for('register'))
        
        hashed_pw = generate_password_hash(password)
        user = User(username=username, email=email, password=hashed_pw)
        db.session.add(user)
        db.session.commit()
        flash('تم التسجيل بنجاح! يمكنك تسجيل الدخول الآن.')
        return redirect(url_for('login'))
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username_or_email = request.form['email']
        password = request.form['password']
        user = User.query.filter(or_(User.email == username_or_email, User.username == username_or_email)).first()
        if user and check_password_hash(user.password, password):
            login_user(user)
            return redirect(url_for('dashboard'))
        flash('بيانات الدخول غير صحيحة!')
    return render_template('login.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('home'))

@app.route('/dashboard')
@login_required
def dashboard():
    orders = Order.query.filter_by(user_id=current_user.id).all()
    return render_template('dashboard.html', orders=orders)

# Admin: إدارة المنتجات
@app.route('/admin/products')
@login_required
def admin_products():
    if not current_user.is_admin:
        return redirect(url_for('home'))
    products = Product.query.all()
    return render_template('admin_products.html', products=products)

@app.route('/admin/products/add', methods=['GET', 'POST'])
@login_required
def add_product():
    if not current_user.is_admin:
        return redirect(url_for('home'))
    if request.method == 'POST':
        name = request.form['name']
        price = float(request.form['price'])
        category = request.form['category']
        image = request.form['image']
        product = Product(name=name, price=price, category=category, image=image)
        db.session.add(product)
        db.session.commit()
        flash('تمت إضافة المنتج بنجاح!')
        return redirect(url_for('admin_products'))
    return render_template('add_product.html')

@app.route('/admin/products/edit/<int:product_id>', methods=['GET', 'POST'])
@login_required
def edit_product(product_id):
    if not current_user.is_admin:
        return redirect(url_for('home'))
    product = Product.query.get_or_404(product_id)
    if request.method == 'POST':
        product.name = request.form['name']
        product.price = float(request.form['price'])
        product.category = request.form['category']
        product.image = request.form['image']
        db.session.commit()
        flash('تم تحديث المنتج!')
        return redirect(url_for('admin_products'))
    return render_template('edit_product.html', product=product)

@app.route('/admin/products/delete/<int:product_id>')
@login_required
def delete_product(product_id):
    if not current_user.is_admin:
        return redirect(url_for('home'))
    product = Product.query.get_or_404(product_id)
    db.session.delete(product)
    db.session.commit()
    flash('تم حذف المنتج!')
    return redirect(url_for('admin_products'))

# طلب المنتجات
@app.route('/order', methods=['GET', 'POST'])
@login_required
def order():
    products = Product.query.all()
    if request.method == 'POST':
        items = []
        total = 0
        for product in products:
            qty = int(request.form.get(f'quantity_{product.id}', 0))
            if qty > 0:
                items.append({'product': product, 'quantity': qty})
                total += product.price * qty
        if items:
            new_order = Order(user_id=current_user.id, total_price=total, status='Pending')
            db.session.add(new_order)
            db.session.commit()
            for item in items:
                order_item = OrderItem(order_id=new_order.id, product_id=item['product'].id, quantity=item['quantity'])
                db.session.add(order_item)
            db.session.commit()
            flash('تم إرسال الطلب بنجاح!')
            return redirect(url_for('dashboard'))
        else:
            flash('يجب اختيار منتج واحد على الأقل.')
    return render_template('order.html', products=products)

# إدارة الطلبات للمشرف
@app.route('/admin/orders')
@login_required
def admin_orders():
    if not current_user.is_admin:
        return redirect(url_for('home'))
    orders = Order.query.order_by(Order.created_at.desc()).all()
    return render_template('admin_orders.html', orders=orders)

@app.route('/admin/orders/complete/<int:order_id>')
@login_required
def complete_order(order_id):
    if not current_user.is_admin:
        return redirect(url_for('home'))
    order = Order.query.get_or_404(order_id)
    order.status = 'Completed'
    db.session.commit()
    flash('تم تغيير حالة الطلب إلى مكتمل!')
    return redirect(url_for('admin_orders'))
