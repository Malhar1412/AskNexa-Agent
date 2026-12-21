from alembic import context
from sqlalchemy import create_engine, pool

from app.core.config import database_url

target = context.get_x_argument(as_dictionary=True).get("target", "dev")
if target not in {"dev", "test"}:
    raise ValueError("Choose dev or test")

url = database_url(testing=target == "test", migration=True)
with create_engine(url, poolclass=pool.NullPool).connect() as connection:
    context.configure(connection=connection)
    with context.begin_transaction():
        context.run_migrations()
