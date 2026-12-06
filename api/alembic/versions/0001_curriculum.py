"""Create curriculum tables.

Revision ID: 0001_curriculum
Revises:
"""
from alembic import op
import sqlalchemy as sa


revision = "0001_curriculum"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "subjects",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("slug", sa.String(length=100), nullable=False),
        sa.Column("title", sa.String(length=160), nullable=False),
        sa.Column("category", sa.String(length=80), nullable=False),
        sa.Column("description", sa.Text(), nullable=False),
        sa.Column("icon", sa.String(length=40), nullable=False),
    )
    op.create_index("ix_subjects_slug", "subjects", ["slug"], unique=True)
    op.create_index("ix_subjects_title", "subjects", ["title"], unique=False)
    op.create_index("ix_subjects_category", "subjects", ["category"], unique=False)
    op.create_table(
        "topics",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("slug", sa.String(length=140), nullable=False),
        sa.Column("title", sa.String(length=180), nullable=False),
        sa.Column("description", sa.Text(), nullable=False),
        sa.Column("subject_id", sa.Integer(), nullable=False),
        sa.ForeignKeyConstraint(["subject_id"], ["subjects.id"], ondelete="CASCADE"),
    )
    op.create_index("ix_topics_slug", "topics", ["slug"], unique=True)
    op.create_index("ix_topics_title", "topics", ["title"], unique=False)
    op.create_index("ix_topics_subject_title", "topics", ["subject_id", "title"], unique=False)


def downgrade() -> None:
    op.drop_index("ix_topics_subject_title", table_name="topics")
    op.drop_index("ix_topics_title", table_name="topics")
    op.drop_index("ix_topics_slug", table_name="topics")
    op.drop_table("topics")
    op.drop_index("ix_subjects_category", table_name="subjects")
    op.drop_index("ix_subjects_title", table_name="subjects")
    op.drop_index("ix_subjects_slug", table_name="subjects")
    op.drop_table("subjects")
