# ICT712 Web Project

Tutorial Part A: session counter, login, contact form and registration.

## How to run on a Mac

Open Terminal in this folder and run these commands one at a time:

    python3.14 -m venv venv
    source venv/bin/activate
    python -m pip install -r requirements.txt
    python manage.py migrate
    python manage.py createsuperuser
    python manage.py runserver

Then open http://127.0.0.1:8000 in the browser.
