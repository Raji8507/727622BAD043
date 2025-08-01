# Budget Management System

A full-stack budget management system with role-based access control, built with Flask (backend) and React (frontend).

## 🚀 Features

### 🧠 User Roles
- **Admin**: Final approval authority, user management, system overview
- **Finance**: Approve/reject requests after HOD approval
- **HOD (Head of Department)**: Approve/reject requests from their department
- **Department User**: Create and track budget requests

### 🔐 Authentication
- JWT-based authentication
- Role-based route protection
- Secure password hashing

### 📋 Core Functionality
- **Multi-level Approval Workflow**: HOD → Finance → Admin
- **Real-time Dashboard**: Role-specific statistics and charts
- **Request Management**: Create, track, approve/reject budget requests
- **User Management**: Admin can manage user accounts
- **Responsive Design**: Works on desktop and mobile devices

## 🛠️ Technology Stack

### Backend
- **Flask** - Web framework
- **SQLAlchemy** - ORM for database operations
- **Flask-JWT-Extended** - JWT authentication
- **SQLite** - Database
- **Flask-CORS** - Cross-origin resource sharing

### Frontend
- **React** - Frontend library
- **React Router** - Client-side routing
- **Tailwind CSS** - Styling
- **Axios** - HTTP client
- **Recharts** - Charts and data visualization

## 📁 Project Structure

```
budget-management-system/
├── backend/
│   ├── app.py              # Main Flask application
│   ├── models.py           # Database models
│   ├── routes.py           # API endpoints
│   ├── init_db.py          # Database initialization script
│   └── requirements.txt    # Python dependencies
└── frontend/
    ├── public/
    │   └── index.html
    ├── src/
    │   ├── components/     # Reusable components
    │   ├── pages/          # Page components
    │   ├── context/        # React contexts
    │   ├── services/       # API services
    │   ├── App.js          # Main app component
    │   └── index.js        # Entry point
    ├── package.json        # Node.js dependencies
    └── tailwind.config.js  # Tailwind configuration
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Node.js 14+
- npm or yarn

### Backend Setup

1. **Navigate to backend directory**
   ```bash
   cd budget-management-system/backend
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Initialize database with sample data**
   ```bash
   python init_db.py
   ```

5. **Start the Flask server**
   ```bash
   python app.py
   ```

The backend will be running on `http://localhost:5000`

### Frontend Setup

1. **Navigate to frontend directory**
   ```bash
   cd budget-management-system/frontend
   ```

2. **Install dependencies**
   ```bash
   npm install
   ```

3. **Start the React development server**
   ```bash
   npm start
   ```

The frontend will be running on `http://localhost:3000`

## 👥 Demo Users

The system comes pre-loaded with demo users for testing:

| Role | Username | Password | Department |
|------|----------|----------|------------|
| Admin | admin | admin123 | IT |
| Finance | finance1 | finance123 | Finance |
| HOD (IT) | hod_it | hod123 | IT |
| HOD (HR) | hod_hr | hod123 | HR |
| HOD (Marketing) | hod_marketing | hod123 | Marketing |
| Department User | user_it1 | user123 | IT |
| Department User | user_hr1 | user123 | HR |
| Department User | user_marketing1 | user123 | Marketing |
| Department User | user_ops1 | user123 | Operations |

## 🔄 Approval Workflow

1. **Department User** creates a budget request
2. **HOD** reviews and approves/rejects the request
3. If approved by HOD, **Finance** reviews the request
4. If approved by Finance, **Admin** gives final approval
5. Request status is updated and visible to all stakeholders

## 📊 API Endpoints

### Authentication
- `POST /api/login` - User login
- `GET /api/profile` - Get user profile

### Budget Requests
- `POST /api/requests` - Create new request
- `GET /api/requests` - Get requests (role-based filtering)
- `GET /api/requests/pending` - Get pending requests for approval
- `PATCH /api/requests/<id>/approve` - Approve request
- `PATCH /api/requests/<id>/reject` - Reject request
- `GET /api/dashboard/stats` - Get dashboard statistics

### User Management (Admin only)
- `GET /api/users` - Get all users
- `POST /api/users` - Create new user
- `PUT /api/users/<id>` - Update user
- `DELETE /api/users/<id>` - Delete user
- `GET /api/departments` - Get all departments

## 🎨 UI Features

### Role-Based Dashboards
- **Admin**: System-wide statistics, charts, budget overview
- **Finance**: Pending finance approvals, approved requests
- **HOD**: Department-specific requests and approvals
- **Department User**: Personal request tracking and creation

### Responsive Design
- Mobile-friendly navigation
- Adaptive layouts for different screen sizes
- Touch-friendly interface elements

### Interactive Elements
- Modal forms for creating/editing
- Real-time status updates
- Progress indicators for approval workflow
- Confirmation dialogs for critical actions

## 🔧 Configuration

### Environment Variables
Create a `.env` file in the backend directory:

```env
SECRET_KEY=your-secret-key-here
JWT_SECRET_KEY=your-jwt-secret-here
FLASK_ENV=development
```

### Database Configuration
The system uses SQLite by default. To use a different database, update the `SQLALCHEMY_DATABASE_URI` in `app.py`.

## 🧪 Testing

### Manual Testing Workflow
1. Login as different user roles
2. Create budget requests as department users
3. Approve/reject requests through the approval chain
4. Verify role-based access controls
5. Test user management features as admin

### Sample Test Scenarios
- Create a request as `user_it1` and approve it through the chain
- Try accessing admin features with non-admin users
- Test request rejection at different levels
- Verify dashboard statistics update correctly

## 🚀 Deployment

### Backend Deployment
1. Set production environment variables
2. Use a production WSGI server like Gunicorn
3. Configure a production database (PostgreSQL recommended)
4. Set up proper logging and monitoring

### Frontend Deployment
1. Build the production version: `npm run build`
2. Serve static files with a web server (Nginx, Apache)
3. Configure API endpoint for production backend

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📝 License

This project is licensed under the MIT License.

## 🆘 Support

For issues and questions:
1. Check the existing issues in the repository
2. Create a new issue with detailed description
3. Include steps to reproduce any bugs

## 🔮 Future Enhancements

- Email notifications for approval requests
- File attachments for budget requests
- Advanced reporting and analytics
- Budget categories and limits
- Audit trail and activity logs
- Integration with accounting systems