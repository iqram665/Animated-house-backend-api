# Backend Project

This is a standalone Django backend for the animated house portfolio website.

## Setup

1. Install Python 3.11 or newer.
2. Create and activate a virtual environment:
   - Windows:
     ```powershell
     python -m venv .venv
     .\.venv\Scripts\Activate.ps1
     ```
3. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
4. Apply migrations:
   ```powershell
   python manage.py migrate
   ```
5. Run the development server:
   ```powershell
   python manage.py runserver
   ```

## API

- `GET /api/status/` - returns a JSON status response.

## Notes

- This backend is intentionally separate from the React frontend.
- Use `python manage.py createsuperuser` to create an admin user when needed.
