"""Anota en cada conversación por qué canal llegó y quién escribe.

Revision ID: 0003_conversation_channel
Revises: 0002_usage_routine
Create Date: 2026-12-07
"""
import sqlalchemy as sa
from alembic import op

revision = "0003_conversation_channel"
down_revision = "0002_usage_routine"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column(
        "agent_conversations",
        sa.Column("channel", sa.String(32), nullable=False, server_default=sa.text("'consola'")),
    )
    op.add_column("agent_conversations", sa.Column("participant", sa.String(120), nullable=True))
    op.create_index(
        "ix_agent_conversations_channel_updated", "agent_conversations", ["channel", "updated_at"]
    )


def downgrade() -> None:
    op.drop_index("ix_agent_conversations_channel_updated", table_name="agent_conversations")
    op.drop_column("agent_conversations", "participant")
    op.drop_column("agent_conversations", "channel")
