import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy.engine import make_url

load_dotenv(Path(__file__).resolve().parents[2] / ".env")


def database_url(*, testing=False, migration=False):
    key = ("TEST_" if testing else "") + ("MIGRATION_URL" if migration else "DATABASE_URL")
    url = make_url(os.environ[key])
    if url.drivername != "postgresql+psycopg":
        raise ValueError("Expected PostgreSQL with psycopg")
    if testing and url.database != "asknexa_test":
        raise ValueError("Tests require the dedicated asknexa_test database")
    return url
