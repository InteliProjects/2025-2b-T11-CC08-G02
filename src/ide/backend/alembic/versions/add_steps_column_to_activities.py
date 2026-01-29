"""add steps column to activities table

Revision ID: add_steps_column
Revises: add_activity_steps
Create Date: 2025-11-13

"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision = 'add_steps_column'
down_revision = 'add_activity_steps'
branch_labels = None
depends_on = None


def upgrade():
    # Add steps column to activities table to store JSON data
    op.add_column('activities', sa.Column('steps', postgresql.JSON(astext_type=sa.Text()), nullable=True))


def downgrade():
    op.drop_column('activities', 'steps')
