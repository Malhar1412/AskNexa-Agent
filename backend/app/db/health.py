from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError


def is_ready(engine):
    try:
        with engine.connect() as connection:
            return connection.scalar(text("SELECT '[1,2]'::vector <-> '[1,2]'::vector")) == 0
    except SQLAlchemyError:
        return False
