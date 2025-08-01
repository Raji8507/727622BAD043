from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager
from flask_cors import CORS
from datetime import timedelta
import os

app = Flask(__name__)

# Configuration
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'your-secret-key-change-in-production')
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///budget_management.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['JWT_SECRET_KEY'] = os.environ.get('JWT_SECRET_KEY', 'jwt-secret-string-change-in-production')
app.config['JWT_ACCESS_TOKEN_EXPIRES'] = timedelta(hours=24)

# Initialize extensions
db = SQLAlchemy(app)
jwt = JWTManager(app)
CORS(app)

# Import models
from models import User, Department, BudgetRequest

# Import routes
from routes import auth_bp, request_bp, user_bp

# Register blueprints
app.register_blueprint(auth_bp, url_prefix='/api')
app.register_blueprint(request_bp, url_prefix='/api')
app.register_blueprint(user_bp, url_prefix='/api')

def create_tables():
    with app.app_context():
        db.create_all()
        
        # Create default departments if they don't exist
        if not Department.query.first():
            departments = [
                Department(name='IT'),
                Department(name='Finance'),
                Department(name='HR'),
                Department(name='Marketing'),
                Department(name='Operations')
            ]
            for dept in departments:
                db.session.add(dept)
            db.session.commit()
        
        # Create default admin user if doesn't exist
        if not User.query.filter_by(role='admin').first():
            from werkzeug.security import generate_password_hash
            admin = User(
                username='admin',
                password=generate_password_hash('admin123'),
                role='admin',
                department_id=1
            )
            db.session.add(admin)
            db.session.commit()

# Initialize tables when app starts
create_tables()

if __name__ == '__main__':
    app.run(debug=True, port=5000)