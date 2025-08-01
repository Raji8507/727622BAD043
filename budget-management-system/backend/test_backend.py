#!/usr/bin/env python3
"""
Simple test script to verify the backend setup works correctly.
"""
import sys
import os

# Add the current directory to the Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_imports():
    """Test that all required modules can be imported."""
    try:
        import flask
        print("✓ Flask imported successfully")
        
        import flask_sqlalchemy
        print("✓ Flask-SQLAlchemy imported successfully")
        
        import flask_jwt_extended
        print("✓ Flask-JWT-Extended imported successfully")
        
        import flask_cors
        print("✓ Flask-CORS imported successfully")
        
        import werkzeug
        print("✓ Werkzeug imported successfully")
        
        import bcrypt
        print("✓ bcrypt imported successfully")
        
        return True
    except ImportError as e:
        print(f"✗ Import error: {e}")
        return False

def test_app_creation():
    """Test that the Flask app can be created."""
    try:
        from app import app, db
        print("✓ Flask app created successfully")
        
        with app.app_context():
            # Test database connection
            db.create_all()
            print("✓ Database tables created successfully")
            
        return True
    except Exception as e:
        print(f"✗ App creation error: {e}")
        return False

def test_models():
    """Test that the database models work correctly."""
    try:
        from models import User, Department, BudgetRequest
        print("✓ Models imported successfully")
        
        from app import app, db
        with app.app_context():
            # Test creating a department
            dept = Department(name='Test Department')
            db.session.add(dept)
            db.session.commit()
            print("✓ Department model works")
            
            # Test creating a user
            user = User(
                username='testuser',
                role='department_user',
                department_id=dept.id
            )
            user.set_password('testpass')
            db.session.add(user)
            db.session.commit()
            print("✓ User model works")
            
            # Test password verification
            assert user.check_password('testpass')
            print("✓ Password hashing works")
            
            # Clean up
            db.session.delete(user)
            db.session.delete(dept)
            db.session.commit()
            
        return True
    except Exception as e:
        print(f"✗ Models test error: {e}")
        return False

def main():
    """Run all tests."""
    print("🧪 Testing Budget Management System Backend\n")
    
    tests = [
        ("Import Test", test_imports),
        ("App Creation Test", test_app_creation),
        ("Models Test", test_models),
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n📋 {test_name}:")
        if test_func():
            passed += 1
            print(f"✅ {test_name} PASSED")
        else:
            print(f"❌ {test_name} FAILED")
    
    print(f"\n📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! Backend is ready to use.")
        return True
    else:
        print("⚠️  Some tests failed. Please check the errors above.")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)