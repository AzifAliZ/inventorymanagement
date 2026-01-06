# Inventory Management System

A comprehensive full-stack application for tracking inventory, managing assets, and handling repair tickets. Built with a Django REST Framework backend and a React frontend.

## 🚀 Features

- **User Authentication**: Secure login and registration with JWT authentication.
- **Role-Based Access**: Specialized views and capabilities for Admin and Standard users.
- **Dashboard**: Real-time overview of inventory stats and recent activities.
- **Inventory Management**: Track stock levels, categories, and item details.
- **Asset Tracking**: Manage physical assets, assignments, and status.
- **Ticketing System**: Internal repair/issue ticketing system for maintenance requests.
- **Modern UI**: Responsive design built with React and TailwindCSS.

## 🛠 Tech Stack

**Backend**
- Python 3.12+
- Django 6.0
- Django REST Framework
- SQLite (Default database)
- SimpleJWT (Authentication)

**Frontend**
- React 19
- Redux Toolkit (State Management)
- TailwindCSS (Styling)
- React Router 7
- Recharts (Data Visualization)

## 📦 Installation & Setup

### Prerequisites
- Python 3.x installed
- Node.js and npm installed

### 1. Backend Setup

Navigate to the core directory:
```bash
cd core
```

Create and activate a virtual environment (optional but recommended):
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:
```bash
pip install -r requirements.txt
```

Run database migrations:
```bash
python manage.py migrate
```

Start the development server:
```bash
python manage.py runserver
```
The backend API will run at `http://127.0.0.1:8000/`.

### 2. Frontend Setup

Open a new terminal and navigate to the frontend directory:
```bash
cd frontend
```

Install dependencies:
```bash
npm install
```

Start the React development server:
```bash
npm start
```
The application will open at `http://localhost:3000/`.

## 🔑 Default Credentials
(Create a superuser to access the admin panel)
```bash
cd core
python manage.py createsuperuser
```
