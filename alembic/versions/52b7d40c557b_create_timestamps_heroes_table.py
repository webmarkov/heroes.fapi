"""create timestamps heroes table

Revision ID: 52b7d40c557b
Revises: 1a315815b024
Create Date: 2026-05-12 12:43:37.417713

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '52b7d40c557b'
down_revision: Union[str, Sequence[str], None] = '1a315815b024'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('heroes', sa.Column('created_at', sa.DateTime, nullable=False, server_default=sa.func.now()))
    op.add_column('heroes', sa.Column('updated_at', sa.DateTime, nullable=False, server_default=sa.func.now(), onupdate=sa.func.now()))
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('heroes', 'created_at')
    op.drop_column('heroes', 'updated_at')
    pass
