"""create clone table

Revision ID: xxxx
Revises: (id précédente)
Create Date: YYYY-MM-DD
"""
from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision = "0002_create_clone_table" 
down_revision = "0001_create_avatars_table"
branch_labels = None
depends_on = None

def upgrade():
    op.create_table(
        'clones',  # Nom au pluriel pour cohérence avec le modèle
        sa.Column('id', sa.String(), primary_key=True, index=True),
        sa.Column('name', sa.String(), nullable=False),
        sa.Column('description', sa.Text(), nullable=True),
        sa.Column('created_at', sa.DateTime(), server_default=sa.func.now()),
    )

def downgrade():
    op.drop_table('clones')
