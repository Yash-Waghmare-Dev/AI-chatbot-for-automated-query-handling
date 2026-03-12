from flask import Flask
from flask_cors import CORS
from .config import Config
from flask_login import LoginManager
from .model.user import User
from .utils.db_helper import DatabaseConnection

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    CORS(app, supports_credentials=True)


    login_manager = LoginManager()
    login_manager.init_app(app)
    login_manager.login_view = 'auth.user_login'

    @login_manager.user_loader
    def load_user(user_id):

        query = 'SELECT id, username, email, password_hash, role FROM users WHERE id = %s'
        result = DatabaseConnection.execute_query(query, (user_id,), fetch=True)

        if result:
            user_data = result[0]
            return User(*user_data)
        return None
    
    from .routes.auth_routes import auth_bp
    app.register_blueprint(auth_bp)

    from .routes.admin_routes import admin_bp
    app.register_blueprint(admin_bp)

    from .routes.customer_routes import customer_bp
    app.register_blueprint(customer_bp)


    with app.app_context():
        initialize_database()
        create_default_admin()

    return app


def initialize_database():
    try:
        import psycopg2
        from app.database.init_db import init_database
        init_database()
        print('Database initialized successfully...')
    except Exception as e:
        print(f'Database connection error..{e}')

def create_default_admin():
    admin_username = 'admin'
    admin_email = 'admin@gmail.com'
    admin_password = 'admin@123'
    admin_role = 'admin'

    check_query = 'SELECT id FROM users WHERE email = %s'
    existing_admin = DatabaseConnection.execute_query(check_query, (admin_email,), fetch=True)

    if not existing_admin:
        try:
            from werkzeug.security import generate_password_hash
            import psycopg2
            from psycopg2 import sql

            hash_password = generate_password_hash(admin_password)

            insert_query = sql.SQL(
                "INSERT INTO users (username, email, password_hash, role) VALUES (%s, %s, %s, %s)"
            )

            conn = DatabaseConnection.get_connection()
            cursor = conn.cursor()
            cursor.execute(insert_query, (admin_username, admin_email, hash_password, admin_role))
            conn.commit()
            cursor.close()
            conn.close()

            print('Default admin created')

        except psycopg2.Error as e:
            print(f'Failed to create the default admin: {e}')
    else:
        print('Admin Already exists')


#     db.init_app(app)
#     migrate.init_app(app, db)

#     from app import model

#     login_manager.init_app(app)

#     @login_manager.user_loader
#     def load_user(user_id):
#         return User.query.get(int(user_id))
    
#     bcrypt.init_app(app)

#     login_manager.login_view = 'login.html'

#     from .routes.auth_routes import auth_bp
#     app.register_blueprint(auth_bp)

#     from .routes.admin_routes import admin_bp
#     app.register_blueprint(admin_bp)

#     from .routes.customer_routes import customer_bp
#     app.register_blueprint(customer_bp)

#     with app.app_context():
#         create_default_admin()
        

#     return app


# def create_default_admin():
#     admin_username = 'Admin001'
#     admin_email = 'admin@gmail.com'
#     admin_password = 'admin@123'
#     admin_role = 'admin'
    
#     existing_admin = User.query.filter_by(email = admin_email).first()

#     if not existing_admin:
#         admin = User(
#             username = admin_username,
#             email = admin_email,
#             role = admin_role
#         )

#         admin.set_password(admin_password)

#         db.session.add(admin)
#         db.session.commit()
#         print('Default Admin Created')
#     else:
#         print('Admin Alrady Created')
