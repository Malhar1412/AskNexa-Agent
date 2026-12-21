import pytest
from fastapi.testclient import TestClient
from sqlalchemy.exc import OperationalError

from app.core.config import database_url
from app.main import create_app


def test_real_vector_query():
    with TestClient(create_app(testing=True)) as client:
        response = client.get("/api/v1/health/ready")
        assert response.status_code == 200
        assert response.json() == {"status": "ready"}


def test_outage_keeps_liveness_and_hides_details(monkeypatch):
    def offline(self):
        raise OperationalError(None, None, Exception("private error"))

    monkeypatch.setattr("sqlalchemy.engine.Engine.connect", offline)
    with TestClient(create_app(testing=True)) as client:
        assert client.get("/api/v1/health/live").json() == {"status": "alive"}
        response = client.get("/api/v1/health/ready")
        assert response.status_code == 503
        assert response.json() == {"detail": "Service unavailable"}


@pytest.mark.parametrize("migration", [True, False])
def test_reject_wrong_database(monkeypatch, migration):
    key = "TEST_MIGRATION_URL" if migration else "TEST_DATABASE_URL"
    monkeypatch.setenv(key, "postgresql+psycopg:///asknexa_dev")
    with pytest.raises(ValueError, match="asknexa_test"):
        database_url(testing=True, migration=migration)
