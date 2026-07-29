# SmartQuiz Portal

SmartQuiz Portal is a Django-based online assessment platform for students and professors. It supports user registration, login, quiz creation, question management, quiz delivery, and result tracking through professor and student dashboards.

## Features

- Professor account registration and login
- Create quizzes and add questions
- Student registration, login, and quiz participation
- Quiz list and dashboard views
- Store and display quiz results
- Django-admin integration for management

## Project Structure

- `accounts/` — user management, registration, login, authentication
- `exams/` — quiz and question models, forms, views
- `results/` — result tracking and display
- `templates/` — HTML templates for the app
- `smartquiz/` — Django project settings, URLs, WSGI
- `manage.py` — Django project entrypoint

## Requirements

- Python 3.11+ (tested with Python 3.14)
- Django 4.2.x

## Setup

1. Clone the repository or copy the project files:
   ```bash
   git clone https://github.com/samansania/SmartQuiz-Portal.git
   cd "smartquiz portal"
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   .\venv\Scripts\activate
   ```

3. Install Django:
   ```bash
   pip install django
   ```

4. Apply migrations:
   ```bash
   python manage.py migrate
   ```

5. (Optional) Create a superuser:
   ```bash
   python manage.py createsuperuser
   ```

6. Run the development server:
   ```bash
   python manage.py runserver
   ```

7. Open the app in a browser:
   ```text
   http://127.0.0.1:8000/
   ```

## Notes

- The project currently uses SQLite (`db.sqlite3`)
- `DEBUG` is enabled in `smartquiz/settings.py`; do not use this configuration in production
- The repository is available at: https://github.com/samansania/SmartQuiz-Portal
