from flask import Blueprint, request, flash, render_template, url_for, redirect
from flask_login import login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from ..model.user import User
import psycopg2
from psycopg2 import sql
from ..utils.decorators import role_required
from ..utils.db_helper import DatabaseConnection


auth_bp = Blueprint(
    'auth',
    __name__,
    template_folder='./templates'
)


@auth_bp.route('/')
def home():
    return redirect(url_for('auth.user_login'))



@auth_bp.route('/register', methods=['GET', 'POST'])
def register_user():
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        user_role = 'customer'

        if not username or not email or not password:
            flash('All fields are required')
            return redirect(url_for('auth.register_user'))
        
        check_query = 'SELECT id FROM users WHERE email = %s'
        existing_user = DatabaseConnection.execute_query(check_query, (email,), fetch=True)
        
        if existing_user:
            flash('USer is already exists')
            return redirect(url_for('auth.user_login'))
        
        try:
            hash_password = generate_password_hash(password)

            insert_query = sql.SQL(
                'INSERT INTO users (username, email, password_hash, role) VALUES (%s, %s, %s, %s)'
            )

            conn = DatabaseConnection.get_connection()
            cursor = conn.cursor()
            cursor.execute(insert_query, (username, email, hash_password, user_role))
            conn.commit()
            conn.close()

            flash('User Register successfully')

            return redirect(url_for('auth.user_login'))
        except psycopg2.Error as e :

            flash('Register failed')
            return redirect(url_for('auth.user_register'))
        
    return render_template('register.html')



@auth_bp.route('/login', methods=['GET', "POST"])
def user_login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')

        query = 'SELECT id, username, email, password_hash, role FROM users WHERE email = %s'
        result = DatabaseConnection.execute_query(query, (email,), fetch=True)

        if result:
            user_data = result[0]
            user_id, username, user_email, password_hash, role = user_data

            if check_password_hash(password_hash, password):
                print('Login Successfully')

                user = User(
                    id = user_id,
                    username = username,
                    email = user_email,
                    password_hash = password_hash,
                    role = role
                )

                login_user(user)

                if role == 'admin':
                    return redirect('/admin/admin-dashboard')
                if role == 'customer':
                    return redirect('/customer/customer-dashboard')
            else:
                print('Login Failed')
                flash("Login Failed - Invalid Credential")
        else:
            flash("Login failed - invalid credential")
    return render_template('login.html')



@auth_bp.route('/logout')
@login_required
def user_logout():
    logout_user()
    return redirect(url_for('auth.user_login'))