"""Enable vector operations without creating product tables."""
from alembic import op

revision = "0001_vector"
down_revision = None


def upgrade():
    op.execute("CREATE EXTENSION IF NOT EXISTS vector")


def downgrade():
    # Other objects may depend on this shared extension. Keep it installed.
    pass
