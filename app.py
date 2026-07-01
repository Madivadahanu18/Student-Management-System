import os
from flask import Flask, redirect, url_for, session
from database.db import close_db, init_db
from database.seed import seed_data

def create_app():
    app = Flask(__name__)
    
    # Configure Application Keys & Paths
    app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'super-secret-key-for-development')
    app.config['DATABASE'] = os.path.join(app.root_path, 'sms.db')

    # Register Blueprints
    from routes.auth import auth_bp
    from routes.student import student_bp
    from routes.faculty import faculty_bp
    from routes.admin import admin_bp
    from routes.api import api_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(student_bp)
    app.register_blueprint(faculty_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(api_bp)

    # Root route redirection
    @app.route('/')
    def index():
        if 'user_id' in session:
            role = session.get('user_role')
            if role == 'admin':
                return redirect(url_for('admin.dashboard'))
            elif role == 'faculty':
                return redirect(url_for('faculty.dashboard'))
            elif role == 'student':
                return redirect(url_for('student.dashboard'))
        return redirect(url_for('auth.login'))

    # Hook database close teardowns
    app.teardown_appcontext(close_db)

    # Initialize and seed database on startup
    with app.app_context():
        init_db()
        seed_data()

    return app

if __name__ == '__main__':
    app = create_app()
    print("Starting Student Management System...")
    app.run(host='127.0.0.1', port=5000, debug=True)
