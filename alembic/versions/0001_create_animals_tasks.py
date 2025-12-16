"""create animals and tasks tables

Revision ID: 0001
Revises:
Create Date: 2025-12-16 00:00:00.000000
"""
from alembic import op
import sqlalchemy as sa

# ідентифікатори ревізій, які використовує Alembic.
revision = '0001'
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        'animals',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('name', sa.String(), nullable=False),
        sa.Column('age', sa.Integer(), nullable=False),
        sa.Column('adopted', sa.Boolean(), nullable=True),
    )

    op.create_table(
        'tasks',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('title', sa.String(), nullable=False),
        sa.Column('description', sa.String(), nullable=True),
        sa.Column('completed', sa.Boolean(), nullable=True),
    )


def downgrade():
    op.drop_table('tasks')
    op.drop_table('animals')

