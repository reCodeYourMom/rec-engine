"""create clone table

Revision ID: xxxx
Revises: (id précédente)
Create Date: YYYY-MM-DD
"""
from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision = 'xxxx'
down_revision = '(id précédente)'
branch_labels = None
depends_on = None

def upgrade():
    op.create_table(
        'clone',
        sa.Column('id', sa.String(), primary_key=True, index=True),
        sa.Column('name', sa.String(), nullable=False),
        sa.Column('description', sa.Text(), nullable=True),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.func.now()),
    )

def downgrade():
    op.drop_table('clone')
