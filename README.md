# E-commerce Python Pet Store

A Django-based pet supply e-commerce project.

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/.

Use `python manage.py createsuperuser` to access the Django admin at http://127.0.0.1:8000/admin/.

## Test

```powershell
python manage.py test
```
