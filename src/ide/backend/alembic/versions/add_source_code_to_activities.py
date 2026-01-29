"""add source_code to activities

Revision ID: add_source_code_001
Revises: 
Create Date: 2025-01-13 10:00:00.000000

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'add_source_code_001'
down_revision = 'add_steps_column'
branch_labels = None
depends_on = None


def upgrade():
    # Add source_code column to activities table
    op.add_column('activities', sa.Column('source_code', sa.Text(), nullable=True))


def downgrade():
    # Remove source_code column from activities table
    op.drop_column('activities', 'source_code')
