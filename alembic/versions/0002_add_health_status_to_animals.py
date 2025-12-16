"""add health_status to animals

Revision ID: 0002
Revises: 0001
Create Date: 2025-12-16 00:01:00.000000
"""
from alembic import op
import sqlalchemy as sa

# ідентифікатори ревізій, які використовує Alembic.
revision = '0002'
down_revision = '0001'
branch_labels = None
depends_on = None


def upgrade():
    op.add_column('animals', sa.Column('health_status', sa.String(), nullable=False, server_default='unknown'))


def downgrade():
    op.drop_column('animals', 'health_status')

