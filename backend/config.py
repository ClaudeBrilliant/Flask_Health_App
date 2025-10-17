import os

from flask.cli import load_dotenv

load_dotenv()

class Config:
    # Use Neon DB if DATABASE_URL is provided; else fall back to local Postgres
    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URL"
    )

    # Neon requires SSL; add safe SSL options automatically if using Neon
    if "neon.tech" in SQLALCHEMY_DATABASE_URI:
        SQLALCHEMY_ENGINE_OPTIONS = {
            "connect_args": {
                "sslmode": "require"
            }
        }
    else:
        SQLALCHEMY_ENGINE_OPTIONS = {}

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY", "supersecretkey")
