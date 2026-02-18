# Banking_System

A Django-based REST API for a simple banking system. This project includes a Django project (`abs_backend`) and a single app (`banking`) that contains models, serializers, and views for the banking functionality.

## Features

- Django REST API endpoints for banking operations (accounts, transactions, users).
- Uses SQLite by default for quick local development.
- Built with Django and Django REST Framework.

## Tech stack

- Python 3.12
- Django 6.x
- Django REST Framework

See `requirements.txt` for exact package versions: [requirements.txt](requirements.txt)

## Repository layout

- [abs_backend/](abs_backend/): Django project settings and entry points
  - [abs_backend/settings.py](abs_backend/settings.py)
  - [abs_backend/urls.py](abs_backend/urls.py)
- [banking/](banking/): main application containing models, views and serializers
  - [banking/models.py](banking/models.py)
  - [banking/serializers.py](banking/serializers.py)
  - [banking/views.py](banking/views.py)
  - [banking/urls.py](banking/urls.py)
- `manage.py`: Django CLI entry
- `db.sqlite3`: default development database (SQLite)

## Quickstart (local development)

1. Create a virtual environment (recommended) and activate it:

```bash
python -m venv .venv
source .venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Apply database migrations:

```bash
python manage.py migrate
```

4. Create a superuser (optional, useful for admin access):

```bash
python manage.py createsuperuser
```

5. Run the development server:

```bash
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser. The Django REST Framework browsable API will be available for registered endpoints.

## Environment & Configuration

- By default the project uses SQLite (`db.sqlite3`) for development.
- For production, configure a proper database (Postgres, MySQL) and set the necessary environment variables.
- Important settings to configure in production:
  - `SECRET_KEY` — set to a secure, unpredictable value.
  - `DEBUG=False`
  - `ALLOWED_HOSTS` — set to your domain(s).

You can inspect the Django settings file here: [abs_backend/settings.py](abs_backend/settings.py)

## API Endpoints

Endpoint paths are defined in the app and project URL files. Check:

- [banking/urls.py](banking/urls.py)
- [abs_backend/urls.py](abs_backend/urls.py)

Typical endpoints you might find or add (examples):

- `GET /api/accounts/` — list accounts
- `POST /api/accounts/` — create account
- `GET /api/accounts/{id}/` — retrieve account
- `POST /api/transactions/` — create transaction

Replace these with the actual endpoints implemented in `banking/urls.py`.

## Running tests

Run the Django test suite:

```bash
python manage.py test
```

## Contributing

- Fork the repository and create a feature branch.
- Ensure code follows the existing style and include tests for new functionality.
- Submit a pull request with a clear description of changes.

## Notes for maintainers

- The project contains a virtual environment under `env/` in this workspace. For portability, create a fresh virtual environment when deploying or onboarding new contributors.
- Keep `requirements.txt` up-to-date by running `pip freeze > requirements.txt` from a clean environment.

## License

This repository does not include a license file. Add a `LICENSE` if you want to make the project open-source under a specific license.

## Where to look next

- Check app URL routes: [banking/urls.py](banking/urls.py)
- Check project URL routing: [abs_backend/urls.py](abs_backend/urls.py)
- Update README with specific API examples once endpoints are finalized.

---

If you'd like, I can:
- add example curl/postman requests for the implemented endpoints
- generate a simple OpenAPI schema and include it here
- add a `DEV.md` with developer-specific instructions

Let me know which you'd prefer next.
