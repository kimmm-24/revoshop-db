import os

from dotenv import load_dotenv

load_dotenv()


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key")

    # Format: postgresql://user:password@host/dbname
    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URL", "postgresql://postgres:password@localhost/revoshop_db"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
