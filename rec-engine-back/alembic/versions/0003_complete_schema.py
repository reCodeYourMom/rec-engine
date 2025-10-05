"""create complete schema for rec-engine

Revision ID: 0003_complete_schema
Revises: 0002_create_clone_table
Create Date: 2025-10-05 12:00:00.000000

"""
from alembic import op
import sqlalchemy as sa
from datetime import datetime

# revision identifiers, used by Alembic.
revision = '0003_complete_schema'
down_revision = '0002_create_clone_table'
branch_labels = None
depends_on = None


def upgrade():
    """
    Crée toutes les tables nécessaires pour REC ENGINE:
    - clones (déjà créée mais on s'assure qu'elle existe)
    - looks (variantes visuelles des clones)
    - voices (variantes vocales des clones)
    - scripts (textes à synthétiser)
    - video_projects (projets de génération vidéo)
    """

    # Corriger le nom de table si nécessaire (clone -> clones)
    # Note: si la migration précédente a déjà créé 'clone', on doit la renommer
    try:
        op.rename_table('clone', 'clones')
    except:
        # Si la table n'existe pas ou est déjà nommée 'clones', on continue
        pass

    # Table looks
    op.create_table(
        'looks',
        sa.Column('id', sa.String(), primary_key=True, index=True),
        sa.Column('clone_id', sa.String(), sa.ForeignKey('clones.id', ondelete='CASCADE'), nullable=False),
        sa.Column('name', sa.String(), nullable=False),
        sa.Column('decor_context', sa.Text(), nullable=True),
        sa.Column('video_source_path', sa.String(), nullable=True),
        sa.Column('face_path', sa.String(), nullable=True),
        sa.Column('audio_path', sa.String(), nullable=True),
        sa.Column('created_at', sa.DateTime(), server_default=sa.func.now(), nullable=False),
    )

    # Table voices
    op.create_table(
        'voices',
        sa.Column('id', sa.String(), primary_key=True, index=True),
        sa.Column('clone_id', sa.String(), sa.ForeignKey('clones.id', ondelete='CASCADE'), nullable=False),
        sa.Column('language', sa.String(), nullable=False, default='fr'),
        sa.Column('emotions', sa.JSON(), nullable=True),  # Liste d'émotions supportées
        sa.Column('model_path', sa.String(), nullable=True),
        sa.Column('created_at', sa.DateTime(), server_default=sa.func.now(), nullable=False),
    )

    # Table scripts
    op.create_table(
        'scripts',
        sa.Column('id', sa.String(), primary_key=True, index=True),
        sa.Column('clone_id', sa.String(), sa.ForeignKey('clones.id', ondelete='CASCADE'), nullable=True),
        sa.Column('content', sa.Text(), nullable=False),
        sa.Column('duration_estimate', sa.Float(), nullable=True),  # Durée estimée en secondes
        sa.Column('created_at', sa.DateTime(), server_default=sa.func.now(), nullable=False),
    )

    # Table video_projects
    op.create_table(
        'video_projects',
        sa.Column('id', sa.String(), primary_key=True, index=True),
        sa.Column('clone_id', sa.String(), sa.ForeignKey('clones.id', ondelete='SET NULL'), nullable=True),
        sa.Column('look_id', sa.String(), sa.ForeignKey('looks.id', ondelete='SET NULL'), nullable=True),
        sa.Column('voice_id', sa.String(), sa.ForeignKey('voices.id', ondelete='SET NULL'), nullable=True),
        sa.Column('script_id', sa.String(), sa.ForeignKey('scripts.id', ondelete='SET NULL'), nullable=True),
        sa.Column('status', sa.String(), nullable=False, default='pending'),  # pending, processing, completed, failed
        sa.Column('output_path', sa.String(), nullable=True),
        sa.Column('created_at', sa.DateTime(), server_default=sa.func.now(), nullable=False),
        sa.Column('updated_at', sa.DateTime(), server_default=sa.func.now(), onupdate=sa.func.now(), nullable=False),
    )

    # Ajouter des index pour améliorer les performances
    op.create_index('idx_looks_clone_id', 'looks', ['clone_id'])
    op.create_index('idx_voices_clone_id', 'voices', ['clone_id'])
    op.create_index('idx_scripts_clone_id', 'scripts', ['clone_id'])
    op.create_index('idx_video_projects_status', 'video_projects', ['status'])


def downgrade():
    """
    Supprime toutes les tables créées dans upgrade()
    """
    op.drop_index('idx_video_projects_status', table_name='video_projects')
    op.drop_index('idx_scripts_clone_id', table_name='scripts')
    op.drop_index('idx_voices_clone_id', table_name='voices')
    op.drop_index('idx_looks_clone_id', table_name='looks')

    op.drop_table('video_projects')
    op.drop_table('scripts')
    op.drop_table('voices')
    op.drop_table('looks')
