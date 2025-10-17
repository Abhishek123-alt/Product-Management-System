## Product Management System (FastAPI)

Simple FastAPI app for managing products and users. Built with Python, organized with routers, and ready to run locally or with Docker.

### Quick start (Windows PowerShell)

1) Create and activate a virtual environment

```powershell
python -m venv venv
venv\Scripts\Activate.ps1
```

2) Install dependencies

```powershell
pip install -r requirements.txt
```

3) Configure the database

- Update `database_config.py` with your connection string or environment variables as needed.

4) Run the API

```powershell
uvicorn main:app --reload
```

5) Open the docs

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

### Project structure (short)

```
product_management_system/
  main.py               # FastAPI app entry
  routers.py            # Includes/attaches routers
  products/             # Product routes, models, services
  users/                # User routes, models, services
  database_config.py    # DB connection setup
  celery_config.py      # Celery configuration (optional)
  requirements.txt
  DockerFile
```

### Environment variables (optional)

You can export env vars before running if you prefer not to hardcode settings:

```powershell
$env:DATABASE_URL = "postgresql+psycopg2://user:password@localhost:5432/dbname"
```

Then make sure `database_config.py` reads from env when available.

### Celery worker (optional)

If you use background tasks with Celery, set up a broker (e.g. Redis) and run:

```powershell
celery -A celery_config.celery_app worker --loglevel=info
```

Adjust the module path if your Celery app is named differently.

### Run with Docker

Build and run from the project root:

```powershell
docker build -t product-management-api -f DockerFile .
docker run -p 8000:8000 --env-file .env product-management-api
```

If you don't use an `.env` file, pass needed env vars with `-e` flags.

### Common commands

- Install a new package:

```powershell
pip install <package> && pip freeze > requirements.txt
```

- Format (if you use black/ruff):

```powershell
black .
ruff check . --fix
```

### Notes

- Default dev server runs at `http://127.0.0.1:8000`.
- Update `routers.py` if you add new modules so they are included in the app.
- Keep `requirements.txt` in sync when you add or update packages.


