"""add activity steps table

Revision ID: add_activity_steps
Revises: add_chat_tables
Create Date: 2025-11-13

"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision = 'add_activity_steps'
down_revision = 'add_chat_tables'
branch_labels = None
depends_on = None


def upgrade():
    # Create activity_steps table
    op.create_table(
        'activity_steps',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('activity_id', sa.Integer(), nullable=False),
        sa.Column('step_order', sa.Integer(), nullable=False),
        sa.Column('step_type', sa.String(), nullable=False),
        sa.Column('step_data', postgresql.JSON(astext_type=sa.Text()), nullable=True),
        sa.Column('status', sa.String(), nullable=False, server_default='pending'),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True),
        sa.Column('updated_at', sa.DateTime(timezone=True), nullable=True),
        sa.ForeignKeyConstraint(['activity_id'], ['activities.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_activity_steps_id'), 'activity_steps', ['id'], unique=False)


def downgrade():
    op.drop_index(op.f('ix_activity_steps_id'), table_name='activity_steps')
    op.drop_table('activity_steps')
