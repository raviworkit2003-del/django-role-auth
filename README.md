# Django Role-Based Authentication

A Django project implementing role-based authentication with separate dashboards for:

- Admin
- Seller
- Client

## Features
- User authentication (login/logout)
- Role-based dashboard redirection
- Django session-based authentication
- Admin panel user management

## Tech Stack
- Python
- Django
- HTML

## Setup Instructions

**```bash**
git clone https://github.com/raviworkit2003-del/django-role-auth.git
cd django-role-auth
python -m venv venv
venv\Scripts\activate
pip install django
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
**```**

Access

Admin panel: /admin

Login page: /login


---

## Final commands (one last time)

```bash
git add README.md
git commit -m "Add project README"
git push
