
# Student Management System

## Project Description

The Student Management System is a Django-based web application designed to manage student records, academic departments and courses.

The system provides user authentication, role-based access control, student management, academic management and RESTful API endpoints.

## Technologies Used

- Python
- Django
- Django REST Framework
- SQLite
- PostgreSQL
- HTML and CSS
- WhiteNoise

## Features

- Student registration and management
- Department management
- Course management
- User authentication and permissions
- Search and pagination
- RESTful API for students and courses
- Automated testing

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/RawlzMwenda/student_mgmt_system.git
cd student_mgmt_system
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the project root using `.env.example` as a template.

Set your own SECRET_KEY, DEBUG, ALLOWED_HOSTS and database settings.

### 6. Apply Database Migrations

```bash
python manage.py migrate
```

### 7. Create an Administrator Account

```bash
python manage.py createsuperuser
```

### 8. Collect Static Files

```bash
python manage.py collectstatic
```

### 9. Run the Development Server

```bash
python manage.py runserver
```

Open the application at:

http://127.0.0.1:8000/

## API Endpoints

| Resource | Endpoint |
|---|---|
| Students | `/api/students/` |
| Courses | `/api/courses/` |

## Running Automated Tests

Run all project tests using:

```bash
python manage.py test
```

## License

This project was developed for academic purposes.
