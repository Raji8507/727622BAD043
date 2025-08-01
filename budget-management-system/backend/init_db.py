from app import app, db
from models import User, Department, BudgetRequest
from werkzeug.security import generate_password_hash
from datetime import datetime

def init_database():
    with app.app_context():
        # Drop all tables and recreate
        db.drop_all()
        db.create_all()
        
        # Create departments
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
        
        # Create sample users
        users = [
            # Admin user
            User(username='admin', password=generate_password_hash('admin123'), role='admin', department_id=1),
            
            # Finance users
            User(username='finance1', password=generate_password_hash('finance123'), role='finance', department_id=2),
            
            # HOD users
            User(username='hod_it', password=generate_password_hash('hod123'), role='hod', department_id=1),
            User(username='hod_hr', password=generate_password_hash('hod123'), role='hod', department_id=3),
            User(username='hod_marketing', password=generate_password_hash('hod123'), role='hod', department_id=4),
            
            # Department users
            User(username='user_it1', password=generate_password_hash('user123'), role='department_user', department_id=1),
            User(username='user_it2', password=generate_password_hash('user123'), role='department_user', department_id=1),
            User(username='user_hr1', password=generate_password_hash('user123'), role='department_user', department_id=3),
            User(username='user_marketing1', password=generate_password_hash('user123'), role='department_user', department_id=4),
            User(username='user_ops1', password=generate_password_hash('user123'), role='department_user', department_id=5),
        ]
        
        for user in users:
            db.session.add(user)
        db.session.commit()
        
        # Create sample budget requests
        requests = [
            # IT Department requests
            BudgetRequest(
                title='New Laptops for Development Team',
                description='Need 5 new laptops with high-end specifications for the development team',
                amount=15000.00,
                department_id=1,
                created_by=6,  # user_it1
                status='pending',
                current_level=1
            ),
            BudgetRequest(
                title='Server Upgrade',
                description='Upgrade production servers to handle increased load',
                amount=25000.00,
                department_id=1,
                created_by=7,  # user_it2
                status='pending',
                current_level=2,
                hod_approved=True
            ),
            BudgetRequest(
                title='Software Licenses',
                description='Annual renewal of development software licenses',
                amount=8000.00,
                department_id=1,
                created_by=6,  # user_it1
                status='approved',
                current_level=3,
                hod_approved=True,
                finance_approved=True,
                admin_approved=True
            ),
            
            # HR Department requests
            BudgetRequest(
                title='Training Program Budget',
                description='Budget for employee training and development programs',
                amount=12000.00,
                department_id=3,
                created_by=8,  # user_hr1
                status='pending',
                current_level=1
            ),
            BudgetRequest(
                title='Recruitment Campaign',
                description='Budget for hiring new employees across departments',
                amount=20000.00,
                department_id=3,
                created_by=8,  # user_hr1
                status='rejected',
                current_level=1,
                rejected_by='hod',
                rejection_reason='Budget allocation exceeded for this quarter'
            ),
            
            # Marketing Department requests
            BudgetRequest(
                title='Digital Marketing Campaign',
                description='Q1 digital marketing campaign for new product launch',
                amount=30000.00,
                department_id=4,
                created_by=9,  # user_marketing1
                status='pending',
                current_level=3,
                hod_approved=True,
                finance_approved=True
            ),
            
            # Operations requests
            BudgetRequest(
                title='Office Equipment',
                description='New printers and office furniture for expanded team',
                amount=5000.00,
                department_id=5,
                created_by=10,  # user_ops1
                status='pending',
                current_level=1
            ),
        ]
        
        for req in requests:
            db.session.add(req)
        db.session.commit()
        
        print("Database initialized successfully!")
        print("\nSample Users Created:")
        print("Admin: admin / admin123")
        print("Finance: finance1 / finance123")
        print("HOD IT: hod_it / hod123")
        print("HOD HR: hod_hr / hod123")
        print("HOD Marketing: hod_marketing / hod123")
        print("IT User: user_it1 / user123")
        print("HR User: user_hr1 / user123")
        print("Marketing User: user_marketing1 / user123")
        print("Operations User: user_ops1 / user123")

if __name__ == '__main__':
    init_database()