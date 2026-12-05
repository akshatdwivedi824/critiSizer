"""six-axis ratings, rating pre-screen and comment leads

Revision ID: c3a1f7d2e9b4
Revises: b0820141e6aa
Create Date: 2026-12-05 06:00:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql


# revision identifiers, used by Alembic.
revision: str = 'c3a1f7d2e9b4'
down_revision: Union[str, Sequence[str], None] = 'b0820141e6aa'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column("ratings", sa.Column("source_url", sa.Text(), nullable=True))
    op.add_column(
        "ratings",
        sa.Column("screen_flags", postgresql.JSONB(astext_type=sa.Text()), nullable=True),
    )
    op.add_column("ratings", sa.Column("screen_note", sa.Text(), nullable=True))
    op.add_column("ratings", sa.Column("claim", sa.Text(), nullable=True))
    op.add_column(
        "ratings", sa.Column("screened_at", sa.DateTime(timezone=True), nullable=True)
    )
    op.add_column("ratings", sa.Column("lead_status", sa.String(length=20), nullable=True))
    op.create_check_constraint(
        "ck_ratings_lead_status_allowed",
        "ratings",
        "lead_status IS NULL OR lead_status IN "
        "('candidate', 'approved', 'rejected', 'collected')",
    )

    op.create_table(
        "rating_aspects",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("rating_id", sa.Integer(), nullable=False),
        sa.Column("aspect_id", sa.Integer(), nullable=False),
        sa.Column("value", sa.SmallInteger(), nullable=False),
        sa.CheckConstraint(
            "value >= 0 AND value <= 100", name="ck_rating_aspects_value_range"
        ),
        sa.ForeignKeyConstraint(["aspect_id"], ["aspects.id"]),
        sa.ForeignKeyConstraint(["rating_id"], ["ratings.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("rating_id", "aspect_id"),
    )
    op.create_index(
        op.f("ix_rating_aspects_rating_id"), "rating_aspects", ["rating_id"], unique=False
    )


def downgrade() -> None:
    op.drop_index(op.f("ix_rating_aspects_rating_id"), table_name="rating_aspects")
    op.drop_table("rating_aspects")
    op.drop_constraint("ck_ratings_lead_status_allowed", "ratings", type_="check")
    op.drop_column("ratings", "lead_status")
    op.drop_column("ratings", "screened_at")
    op.drop_column("ratings", "claim")
    op.drop_column("ratings", "screen_note")
    op.drop_column("ratings", "screen_flags")
    op.drop_column("ratings", "source_url")
