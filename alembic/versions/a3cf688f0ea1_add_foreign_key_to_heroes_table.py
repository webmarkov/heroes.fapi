"""add foreign-key to heroes table

Revision ID: a3cf688f0ea1
Revises: 9306642102b2
Create Date: 2026-05-12 13:06:40.150892

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'a3cf688f0ea1'
down_revision: Union[str, Sequence[str], None] = '9306642102b2'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('heroes', sa.Column('user_id', sa.Integer, nullable=True))
    op.create_foreign_key('fk_heroes_user_id_users', 'heroes', 'users', ['user_id'], ['id'], ondelete='CASCADE')
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_constraint('fk_heroes_user_id_users', 'heroes', type_='foreignkey')
    op.drop_column('heroes', 'user_id')
    pass
