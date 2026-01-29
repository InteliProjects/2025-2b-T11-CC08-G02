"""add patient clinical fields

Revision ID: add_patient_clinical_fields
Revises: add_chat_tables
Create Date: 2025-11-17 18:00:00.000000

"""
from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision = 'add_patient_clinical_fields'
down_revision = 'add_chat_tables'
branch_labels = None
depends_on = None


def upgrade() -> None:
    """
    Adiciona campos clínicos à tabela patients:
    - email: Email do paciente
    - phone: Telefone de contato
    - gender: Gênero (other, male, female, etc)
    - dominant_hand: Mão dominante (unknown, left, right)
    - notes: Anotações clínicas
    - address: Endereço completo
    - referral_source: Fonte de encaminhamento
    """
    # Adicionar coluna email
    op.add_column('patients', 
        sa.Column('email', sa.String(length=255), nullable=False, server_default='')
    )
    
    # Adicionar coluna phone
    op.add_column('patients', 
        sa.Column('phone', sa.String(length=20), nullable=False, server_default='')
    )
    
    # Adicionar coluna gender
    op.add_column('patients', 
        sa.Column('gender', sa.String(length=20), nullable=False, server_default='other')
    )
    
    # Adicionar coluna dominant_hand
    op.add_column('patients', 
        sa.Column('dominant_hand', sa.String(length=20), nullable=False, server_default='unknown')
    )
    
    # Adicionar coluna notes
    op.add_column('patients', 
        sa.Column('notes', sa.Text(), nullable=False, server_default='')
    )
    
    # Adicionar coluna address
    op.add_column('patients', 
        sa.Column('address', sa.Text(), nullable=False, server_default='')
    )
    
    # Adicionar coluna referral_source
    op.add_column('patients', 
        sa.Column('referral_source', sa.String(length=255), nullable=False, server_default='')
    )
    
    # Criar índice no email para melhorar performance de buscas
    op.create_index('ix_patients_email', 'patients', ['email'], unique=False)


def downgrade() -> None:
    """Remove os campos clínicos adicionados."""
    op.drop_index('ix_patients_email', table_name='patients')
    op.drop_column('patients', 'referral_source')
    op.drop_column('patients', 'address')
    op.drop_column('patients', 'notes')
    op.drop_column('patients', 'dominant_hand')
    op.drop_column('patients', 'gender')
    op.drop_column('patients', 'phone')
    op.drop_column('patients', 'email')
