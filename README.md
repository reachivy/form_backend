# Django + FastAPI Form Backend

## Setup Instructions

1. Install dependencies:
   pip install -r requirements.txt

2. Run migrations:
   python manage.py makemigrations
   python manage.py migrate

3. (Optional) Create superuser to access admin panel:
   python manage.py createsuperuser

4. Start the backend API:
   uvicorn api:app --reload

## API Endpoints

- POST /submit-form/
  Payload: { "name": "...", "email": "...", "message": "..." }

- GET /form-entries/
  Returns a list of all submitted entries.
