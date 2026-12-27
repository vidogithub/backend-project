# Backend project
A Flask API project for a private Turo -guest - profile system. It is using an app factory, FLASK -SQALchemy, Flask -migrate and environment based configurations.

# Setup (macOS / Linux)

1. Create and activate a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Create your environment file from the template and fill in real values:
   ```bash
   cp .env.example .env
   ```
4. Point Flask at the app and run it:
   ```bash
   export FLASK_APP=run.py
   flask run
   ```
Leaving the virtual environment, run `deactivate`.

# Environment variables

They are set in `.env`, which is loaded with python-dotenv and is never committed to Git.

| Variable | Required | Description |
| `DATABASE_URL` | Production | Database connection string. Development falls back to `sqlite:///dev.db`. |
| `JWT_SECRET` | Production | Secret used to sign JWTs. Development and testing use placeholder values. |
| `APP_CONFIG_NAME` | No | `development` (default), `testing` or `production`. |

Production will not start if `DATABASE_URL` or `JWT_SECRET` are missing.

# Configuration

`create_app(config_name)` selects a config class from `backend_app/config.py` by name:

- `development` uses `DevelopmentConfig` (debug on, SQLite fallback).
- `testing` uses `TestingConfig` (in-memory SQLite by default).
- `production` uses `ProductionConfig` (no fallbacks).

The active config is printed at startup.

# Database migrations

They are run with `FLASK_APP=run.py` set.

```bash
flask db init       # once, creates the migrations/ folder
flask db migrate -m "Describe the change"
flask db upgrade    # apply migrations to the database
```

After changing a model, one has to run `flask db migrate` and then `flask db upgrade` again. GIT: Commit the `migrations/` folder.

# Project structure

backend-project/
├── backend_app/
│ ├── _init_.py # create_app factory
│ ├── config.py # config classes
│ ├── extensions.py # db and migrate objects
│ └── main/ # main blueprint
├── run.py
├── requirements.txt
├── .env.example
└── README.md

