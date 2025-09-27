"""Initial migration - create productos table

Revision ID: 0001
Revises: 
Create Date: 2024-01-01 00:00:00.000000

"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision = '0001'
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    # Create enum type for categoria
    categoria_enum = postgresql.ENUM('Pan', 'Pastelería', 'Bebidas', 'Otros', name='categoriaenum')
    categoria_enum.create(op.get_bind())
    
    # Create productos table
    op.create_table('productos',
        sa.Column('id', sa.Integer(), autoincrement=True, nullable=False),
        sa.Column('nombre', sa.String(length=150), nullable=False),
        sa.Column('sku', sa.String(length=20), nullable=False),
        sa.Column('categoria', categoria_enum, nullable=False),
        sa.Column('precio_unitario', sa.Float(), nullable=False),
        sa.Column('stock', sa.Integer(), nullable=False),
        sa.Column('disponible', sa.Boolean(), nullable=False),
        sa.Column('fecha_registro', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
        sa.Column('fecha_actualizacion', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
        sa.PrimaryKeyConstraint('id')
    )
    
    # Create indexes
    op.create_index(op.f('ix_productos_id'), 'productos', ['id'], unique=False)
    op.create_index(op.f('ix_productos_nombre'), 'productos', ['nombre'], unique=False)
    op.create_index(op.f('ix_productos_sku'), 'productos', ['sku'], unique=True)


def downgrade() -> None:
    # Drop table
    op.drop_table('productos')
    
    # Drop enum type
    op.execute('DROP TYPE categoriaenum')
