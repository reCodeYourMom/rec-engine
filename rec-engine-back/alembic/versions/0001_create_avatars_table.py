"""create avatars table

Revision ID: 0001_create_avatars_table
Revises: 
Create Date: 2025-06-17 12:00:00.000000

"""
from alembic import op
import sqlalchemy as sa

# identifiers for Alembic
revision = '0001_create_avatars_table'
down_revision = None
branch_labels = None
depends_on = None

def upgrade():
    op.create_table(
        'avatars',
        sa.Column('id', sa.String(length=36), primary_key=True),
        sa.Column('file_path', sa.String(), nullable=False),
        sa.Column('created_at', sa.DateTime(), server_default=sa.func.now(), nullable=False),
    )

def downgrade():
    op.drop_table('avatars')
