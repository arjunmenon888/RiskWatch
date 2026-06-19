"""Add per-game AI content generation toggle.

Revision ID: 20260620_0002
Revises: 20260609_0001
Create Date: 2026-06-20
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

revision: str = "20260620_0002"
down_revision: Union[str, None] = "20260609_0001"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    inspector = sa.inspect(op.get_bind())
    if "games" not in inspector.get_table_names():
        return
    existing_columns = {column["name"] for column in inspector.get_columns("games")}
    if "ai_content_enabled" in existing_columns:
        return
    op.add_column(
        "games",
        sa.Column("ai_content_enabled", sa.Boolean(), server_default=sa.false(), nullable=False),
    )


def downgrade() -> None:
    inspector = sa.inspect(op.get_bind())
    if "games" not in inspector.get_table_names():
        return
    existing_columns = {column["name"] for column in inspector.get_columns("games")}
    if "ai_content_enabled" not in existing_columns:
        return
    op.drop_column("games", "ai_content_enabled")
