from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from werkzeug.security import generate_password_hash
from app import db
from models import User, Department, BudgetRequest
from datetime import datetime

# Create blueprints
auth_bp = Blueprint('auth', __name__)
request_bp = Blueprint('requests', __name__)
user_bp = Blueprint('users', __name__)

# Authentication routes
@auth_bp.route('/login', methods=['POST'])
def login():
    try:
        data = request.get_json()
        username = data.get('username')
        password = data.get('password')
        
        if not username or not password:
            return jsonify({'message': 'Username and password are required'}), 400
        
        user = User.query.filter_by(username=username).first()
        
        if user and user.check_password(password) and user.is_active:
            access_token = create_access_token(identity=user.id)
            return jsonify({
                'access_token': access_token,
                'user': user.to_dict()
            }), 200
        
        return jsonify({'message': 'Invalid credentials'}), 401
    
    except Exception as e:
        return jsonify({'message': 'Login failed', 'error': str(e)}), 500

@auth_bp.route('/profile', methods=['GET'])
@jwt_required()
def get_profile():
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        
        if not user:
            return jsonify({'message': 'User not found'}), 404
        
        return jsonify({'user': user.to_dict()}), 200
    
    except Exception as e:
        return jsonify({'message': 'Failed to get profile', 'error': str(e)}), 500

# Budget request routes
@request_bp.route('/requests', methods=['POST'])
@jwt_required()
def create_request():
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        
        if not user:
            return jsonify({'message': 'User not found'}), 404
        
        data = request.get_json()
        title = data.get('title')
        description = data.get('description')
        amount = data.get('amount')
        
        if not all([title, description, amount]):
            return jsonify({'message': 'Title, description, and amount are required'}), 400
        
        try:
            amount = float(amount)
        except ValueError:
            return jsonify({'message': 'Amount must be a valid number'}), 400
        
        budget_request = BudgetRequest(
            title=title,
            description=description,
            amount=amount,
            department_id=user.department_id,
            created_by=current_user_id
        )
        
        db.session.add(budget_request)
        db.session.commit()
        
        return jsonify({
            'message': 'Budget request created successfully',
            'request': budget_request.to_dict()
        }), 201
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': 'Failed to create request', 'error': str(e)}), 500

@request_bp.route('/requests', methods=['GET'])
@jwt_required()
def get_requests():
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        
        if not user:
            return jsonify({'message': 'User not found'}), 404
        
        if user.role == 'admin':
            # Admin can see all requests
            requests = BudgetRequest.query.all()
        elif user.role == 'finance':
            # Finance can see requests that have been approved by HOD
            requests = BudgetRequest.query.filter(BudgetRequest.current_level >= 2).all()
        elif user.role == 'hod':
            # HOD can see requests from their department
            requests = BudgetRequest.query.filter_by(department_id=user.department_id).all()
        else:
            # Department users can only see their own requests
            requests = BudgetRequest.query.filter_by(created_by=current_user_id).all()
        
        return jsonify({
            'requests': [req.to_dict() for req in requests]
        }), 200
    
    except Exception as e:
        return jsonify({'message': 'Failed to get requests', 'error': str(e)}), 500

@request_bp.route('/requests/pending', methods=['GET'])
@jwt_required()
def get_pending_requests():
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        
        if not user:
            return jsonify({'message': 'User not found'}), 404
        
        requests = []
        
        if user.role == 'hod':
            # HOD sees pending requests from their department at level 1
            requests = BudgetRequest.query.filter_by(
                department_id=user.department_id,
                status='pending',
                current_level=1
            ).all()
        elif user.role == 'finance':
            # Finance sees requests at level 2 (approved by HOD)
            requests = BudgetRequest.query.filter_by(
                status='pending',
                current_level=2
            ).all()
        elif user.role == 'admin':
            # Admin sees requests at level 3 (approved by Finance)
            requests = BudgetRequest.query.filter_by(
                status='pending',
                current_level=3
            ).all()
        
        return jsonify({
            'requests': [req.to_dict() for req in requests]
        }), 200
    
    except Exception as e:
        return jsonify({'message': 'Failed to get pending requests', 'error': str(e)}), 500

@request_bp.route('/requests/<int:request_id>/approve', methods=['PATCH'])
@jwt_required()
def approve_request(request_id):
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        
        if not user:
            return jsonify({'message': 'User not found'}), 404
        
        budget_request = BudgetRequest.query.get(request_id)
        
        if not budget_request:
            return jsonify({'message': 'Request not found'}), 404
        
        if budget_request.status != 'pending':
            return jsonify({'message': 'Request is not pending'}), 400
        
        # Check if user has permission to approve at current level
        if user.role == 'hod' and budget_request.current_level == 1:
            if budget_request.department_id != user.department_id:
                return jsonify({'message': 'You can only approve requests from your department'}), 403
            
            budget_request.hod_approved = True
            budget_request.current_level = 2
            
        elif user.role == 'finance' and budget_request.current_level == 2:
            budget_request.finance_approved = True
            budget_request.current_level = 3
            
        elif user.role == 'admin' and budget_request.current_level == 3:
            budget_request.admin_approved = True
            budget_request.status = 'approved'
            
        else:
            return jsonify({'message': 'You do not have permission to approve this request'}), 403
        
        budget_request.updated_at = datetime.utcnow()
        db.session.commit()
        
        return jsonify({
            'message': 'Request approved successfully',
            'request': budget_request.to_dict()
        }), 200
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': 'Failed to approve request', 'error': str(e)}), 500

@request_bp.route('/requests/<int:request_id>/reject', methods=['PATCH'])
@jwt_required()
def reject_request(request_id):
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        
        if not user:
            return jsonify({'message': 'User not found'}), 404
        
        budget_request = BudgetRequest.query.get(request_id)
        
        if not budget_request:
            return jsonify({'message': 'Request not found'}), 404
        
        if budget_request.status != 'pending':
            return jsonify({'message': 'Request is not pending'}), 400
        
        data = request.get_json()
        reason = data.get('reason', '')
        
        # Check if user has permission to reject at current level
        if user.role == 'hod' and budget_request.current_level == 1:
            if budget_request.department_id != user.department_id:
                return jsonify({'message': 'You can only reject requests from your department'}), 403
            budget_request.rejected_by = 'hod'
            
        elif user.role == 'finance' and budget_request.current_level == 2:
            budget_request.rejected_by = 'finance'
            
        elif user.role == 'admin' and budget_request.current_level == 3:
            budget_request.rejected_by = 'admin'
            
        else:
            return jsonify({'message': 'You do not have permission to reject this request'}), 403
        
        budget_request.status = 'rejected'
        budget_request.rejection_reason = reason
        budget_request.updated_at = datetime.utcnow()
        
        db.session.commit()
        
        return jsonify({
            'message': 'Request rejected successfully',
            'request': budget_request.to_dict()
        }), 200
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': 'Failed to reject request', 'error': str(e)}), 500

# User management routes (Admin only)
@user_bp.route('/users', methods=['GET'])
@jwt_required()
def get_users():
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        
        if not user or user.role != 'admin':
            return jsonify({'message': 'Admin access required'}), 403
        
        users = User.query.all()
        return jsonify({
            'users': [u.to_dict() for u in users]
        }), 200
    
    except Exception as e:
        return jsonify({'message': 'Failed to get users', 'error': str(e)}), 500

@user_bp.route('/users', methods=['POST'])
@jwt_required()
def create_user():
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        
        if not user or user.role != 'admin':
            return jsonify({'message': 'Admin access required'}), 403
        
        data = request.get_json()
        username = data.get('username')
        password = data.get('password')
        role = data.get('role')
        department_id = data.get('department_id')
        
        if not all([username, password, role, department_id]):
            return jsonify({'message': 'All fields are required'}), 400
        
        if role not in ['admin', 'finance', 'hod', 'department_user']:
            return jsonify({'message': 'Invalid role'}), 400
        
        if User.query.filter_by(username=username).first():
            return jsonify({'message': 'Username already exists'}), 400
        
        department = Department.query.get(department_id)
        if not department:
            return jsonify({'message': 'Department not found'}), 404
        
        new_user = User(
            username=username,
            password=generate_password_hash(password),
            role=role,
            department_id=department_id
        )
        
        db.session.add(new_user)
        db.session.commit()
        
        return jsonify({
            'message': 'User created successfully',
            'user': new_user.to_dict()
        }), 201
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': 'Failed to create user', 'error': str(e)}), 500

@user_bp.route('/users/<int:user_id>', methods=['PUT'])
@jwt_required()
def update_user(user_id):
    try:
        current_user_id = get_jwt_identity()
        current_user = User.query.get(current_user_id)
        
        if not current_user or current_user.role != 'admin':
            return jsonify({'message': 'Admin access required'}), 403
        
        user_to_update = User.query.get(user_id)
        if not user_to_update:
            return jsonify({'message': 'User not found'}), 404
        
        data = request.get_json()
        
        if 'username' in data:
            if User.query.filter_by(username=data['username']).filter(User.id != user_id).first():
                return jsonify({'message': 'Username already exists'}), 400
            user_to_update.username = data['username']
        
        if 'role' in data:
            if data['role'] not in ['admin', 'finance', 'hod', 'department_user']:
                return jsonify({'message': 'Invalid role'}), 400
            user_to_update.role = data['role']
        
        if 'department_id' in data:
            department = Department.query.get(data['department_id'])
            if not department:
                return jsonify({'message': 'Department not found'}), 404
            user_to_update.department_id = data['department_id']
        
        if 'is_active' in data:
            user_to_update.is_active = data['is_active']
        
        if 'password' in data and data['password']:
            user_to_update.password = generate_password_hash(data['password'])
        
        db.session.commit()
        
        return jsonify({
            'message': 'User updated successfully',
            'user': user_to_update.to_dict()
        }), 200
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': 'Failed to update user', 'error': str(e)}), 500

@user_bp.route('/users/<int:user_id>', methods=['DELETE'])
@jwt_required()
def delete_user(user_id):
    try:
        current_user_id = get_jwt_identity()
        current_user = User.query.get(current_user_id)
        
        if not current_user or current_user.role != 'admin':
            return jsonify({'message': 'Admin access required'}), 403
        
        if current_user_id == user_id:
            return jsonify({'message': 'Cannot delete your own account'}), 400
        
        user_to_delete = User.query.get(user_id)
        if not user_to_delete:
            return jsonify({'message': 'User not found'}), 404
        
        db.session.delete(user_to_delete)
        db.session.commit()
        
        return jsonify({'message': 'User deleted successfully'}), 200
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': 'Failed to delete user', 'error': str(e)}), 500

@user_bp.route('/departments', methods=['GET'])
@jwt_required()
def get_departments():
    try:
        departments = Department.query.all()
        return jsonify({
            'departments': [dept.to_dict() for dept in departments]
        }), 200
    
    except Exception as e:
        return jsonify({'message': 'Failed to get departments', 'error': str(e)}), 500

@request_bp.route('/dashboard/stats', methods=['GET'])
@jwt_required()
def get_dashboard_stats():
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        
        if not user:
            return jsonify({'message': 'User not found'}), 404
        
        stats = {}
        
        if user.role == 'admin':
            stats = {
                'total_requests': BudgetRequest.query.count(),
                'pending_requests': BudgetRequest.query.filter_by(status='pending').count(),
                'approved_requests': BudgetRequest.query.filter_by(status='approved').count(),
                'rejected_requests': BudgetRequest.query.filter_by(status='rejected').count(),
                'total_amount_requested': db.session.query(db.func.sum(BudgetRequest.amount)).scalar() or 0,
                'total_amount_approved': db.session.query(db.func.sum(BudgetRequest.amount)).filter_by(status='approved').scalar() or 0
            }
        elif user.role == 'finance':
            stats = {
                'pending_for_review': BudgetRequest.query.filter_by(status='pending', current_level=2).count(),
                'approved_by_me': BudgetRequest.query.filter(BudgetRequest.finance_approved == True).count(),
                'total_requests': BudgetRequest.query.filter(BudgetRequest.current_level >= 2).count()
            }
        elif user.role == 'hod':
            stats = {
                'pending_for_review': BudgetRequest.query.filter_by(
                    department_id=user.department_id, 
                    status='pending', 
                    current_level=1
                ).count(),
                'approved_by_me': BudgetRequest.query.filter_by(
                    department_id=user.department_id
                ).filter(BudgetRequest.hod_approved == True).count(),
                'department_requests': BudgetRequest.query.filter_by(department_id=user.department_id).count()
            }
        else:
            stats = {
                'my_requests': BudgetRequest.query.filter_by(created_by=current_user_id).count(),
                'approved_requests': BudgetRequest.query.filter_by(created_by=current_user_id, status='approved').count(),
                'pending_requests': BudgetRequest.query.filter_by(created_by=current_user_id, status='pending').count(),
                'rejected_requests': BudgetRequest.query.filter_by(created_by=current_user_id, status='rejected').count()
            }
        
        return jsonify({'stats': stats}), 200
    
    except Exception as e:
        return jsonify({'message': 'Failed to get dashboard stats', 'error': str(e)}), 500