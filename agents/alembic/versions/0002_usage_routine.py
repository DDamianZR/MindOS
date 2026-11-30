"""Añade la rutina y la ejecución a cada turno de uso.

Revision ID: 0002_usage_routine
Revises: 0001_agent_tables
Create Date: 2026-11-30
"""
import sqlalchemy as sa
from alembic import op

revision = "0002_usage_routine"
down_revision = "0001_agent_tables"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column("agent_usage_turns", sa.Column("routine_id", sa.String(36), nullable=True))
    op.add_column("agent_usage_turns", sa.Column("run_id", sa.String(36), nullable=True))
    op.create_index("ix_agent_usage_turns_routine_id", "agent_usage_turns", ["routine_id"])


def downgrade() -> None:
    op.drop_index("ix_agent_usage_turns_routine_id", table_name="agent_usage_turns")
    op.drop_column("agent_usage_turns", "run_id")
    op.drop_column("agent_usage_turns", "routine_id")
