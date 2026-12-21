from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from sqlalchemy import create_engine

from app.core.config import database_url
from app.db.health import is_ready


def create_app(*, testing=False):
    engine = create_engine(database_url(testing=testing), pool_pre_ping=True,
                           pool_timeout=3, connect_args={"connect_timeout": 3})

    @asynccontextmanager
    async def lifespan(app):
        try:
            yield
        finally:
            engine.dispose()

    app = FastAPI(title="AskNexa AI", lifespan=lifespan)

    @app.get("/api/v1/health/live")
    def live():
        return {"status": "alive"}

    @app.get("/api/v1/health/ready")
    def ready():
        if not is_ready(engine):
            raise HTTPException(status_code=503, detail="Service unavailable")
        return {"status": "ready"}

    return app
