
@'
# Employee and Task Management System (ETMS)

A Django-based web application for managing employees, projects, task assignments, and reports with role-based access control.

## Live Demo

**Live Application:** https://employee-task-management-system-b48p.onrender.com/


## Features

- User authentication and role-based access.
- Admin dashboard and employee dashboard.
- Employee management (add, view, update, and delete).
- Project management and employee project membership.
- Task creation, assignment, and status tracking.
- Task priorities and deadlines.
- Admin feedback for task revisions.
- Reports dashboard and CSV exports.
- REST API endpoints for employees and projects.
- Django Admin integration.
- Docker support.
- Static file management using WhiteNoise.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Django 6.1.2 | Backend web framework |
| Django REST Framework | REST API development |
| SQLite | Database |
| HTML, CSS, JavaScript | Frontend |
| Bootstrap | UI styling |
| Docker | Containerization |
| Gunicorn | Production application server |
| WhiteNoise | Static file serving |
| Git and GitHub | Version control |
| Render | Application deployment |

## Project Structure

```text
Employee & Task Management System/
|
|-- accounts/
|-- dashboard/
|-- employees/
|-- projects/
|-- reports/
|-- tasks/
|-- EmployeeTaskManagement/
|-- templates/
|-- static/
|-- docs/
|   |-- ADR-001-Database-Access-Strategy.md
|
|-- Dockerfile
|-- compose.yaml
|-- requirements.txt
|-- manage.py
|-- .gitignore
|-- .dockerignore
```

## Installation and Local Setup

### 1. Clone the Repository

```bash
git clone https://github.com/ahmedbilalaluakikinternship/Employee-Task-Management-System.git
cd Employee-Task-Management-System
```

### 2. Create a Virtual Environment

```bash
python -m venv employee_task_env
```

### 3. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\employee_task_env\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the project root.

Add the following variables with your own values:

```env
DJANGO_SECRET_KEY=your-secret-key
DJANGO_DEBUG=True
DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1
```

Do not share or commit your actual secret key or `.env` file.

### 6. Apply Database Migrations

```bash
python manage.py migrate
```

### 7. Create an Administrator

```bash
python manage.py createsuperuser
```

### 8. Run the Development Server

```bash
python manage.py runserver
```

Open the application:

http://127.0.0.1:8000/

## Application URLs

| URL | Description |
|---|---|
| `/` | Login and account routes |
| `/admin/` | Django Admin |
| `/dashboard/` | Dashboard |
| `/employees/` | Employee management |
| `/projects/` | Project management |
| `/tasks/` | Task management |
| `/reports/` | Reports |
| `/api/employees/` | Employee list API |
| `/api/projects/` | Project list API |
| `/__debug__/` | Django Debug Toolbar |

The Debug Toolbar is intended for development.

## REST API Documentation

The project provides the following list endpoints:

| HTTP Method | Endpoint | Description |
|---|---|---|
| GET | `/api/employees/` | Retrieve employee list |
| GET | `/api/projects/` | Retrieve project list |

**Access control:** Both API list endpoints are restricted to administrator/staff users.

## Database Schema

The application uses SQLite with Django ORM.

### 1. EmployeeProfile

Stores employee profile information.

- `user`: One-to-one relationship with Django User.
- `employee_id`: Unique employee identifier.
- `phone`: Employee phone number.
- `department`: Employee department.
- `designation`: Employee designation.
- `joining_date`: Automatically assigned joining date.

### 2. Project

Stores project information.

- `project_name`: Project name.
- `description`: Project description.
- `start_date`: Project start date.
- `end_date`: Project end date.
- `status`: Planned, Active, Completed, or On Hold.
- `created_by`: User who created the project.
- `created_at`: Creation timestamp.
- `updated_at`: Last update timestamp.

### 3. ProjectMembership

Connects employees with projects.

- `project`: Foreign key to Project.
- `employee`: Foreign key to EmployeeProfile.
- `assigned_at`: Assignment timestamp.

A project and employee combination must be unique.

### 4. Task

Stores task assignment and tracking information.

- `title`: Task title.
- `description`: Task description.
- `project`: Related project.
- `assigned_to`: Assigned employee.
- `assigned_by`: User who created the task.
- `priority`: Low, Medium, or High.
- `status`: Pending, In Progress, Submitted, Revision Required, or Completed.
- `deadline`: Task deadline.
- `admin_feedback`: Optional administrator feedback.
- `created_at`: Creation timestamp.
- `updated_at`: Last update timestamp.

### Database Design Decision

The project uses Django ORM for database operations instead of writing raw SQL queries for regular application operations.

See [ADR-001: Database Access Strategy](docs/ADR-001-Database-Access-Strategy.md).

## Environment Variables

| Variable | Description |
|---|---|
| `DJANGO_SECRET_KEY` | Django secret key |
| `DJANGO_DEBUG` | Enables or disables debug mode |
| `DJANGO_ALLOWED_HOSTS` | Comma-separated list of allowed hosts |

Keep production secrets in the deployment platform's environment settings. Never commit `.env` files.

## Static Files

Static files are collected into the `staticfiles/` directory.

Run:

```bash
python manage.py collectstatic --noinput
```

WhiteNoise is configured to serve static files.

## Docker Setup

The project includes a Dockerfile and Docker Compose configuration.

### Build and Start the Container

```bash
docker compose up --build
```

Open:

http://localhost:8000/

### Stop the Container

```bash
docker compose down
```

The current Compose configuration runs Django's development server inside the container and maps the local SQLite database and media directory.

The Dockerfile production startup command runs database migrations, the `create_admin` management command, and Gunicorn.

## Deployment

The application is deployed on Render.

Deployment configuration is managed through the Render Dashboard rather than a `render.yaml` file.

Configure the required environment variables in the Render service:

- `DJANGO_SECRET_KEY`
- `DJANGO_DEBUG=False`
- `DJANGO_ALLOWED_HOSTS` with the deployed hostname

The Dockerfile provides the production startup command and uses Gunicorn.

After deployment, verify that the application loads and that authentication and core functionality work correctly.

## Testing and Validation

Useful Django validation commands:

```bash
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py migrate --check
python manage.py test
```

Collect static files before running tests when required:

```bash
python manage.py collectstatic --noinput
```

## Version and Release Notes

**Project:** Employee and Task Management System  
**Release:** Initial stable release candidate  
**Version:** 1.0.0  
**Status:** Release candidate prepared

### Release Highlights

- Employee and project management.
- Task assignment and status tracking.
- Role-based access restrictions.
- Reports and CSV exports.
- REST API endpoints.
- Docker configuration.
- Render deployment.
- Security and final testing review.

## Future Improvements

- Add a maintained Postman API collection.
- Expand automated test coverage.
- Improve deployment database persistence.
- Add further API documentation and validation tests.

## Author

**Ahmed Bilal**

GitHub: https://github.com/Ahmedbilalaluakikinternship

## License

No license has currently been specified for this project.
'@ | Set-Content -Path .\README.md -Encoding UTF8

