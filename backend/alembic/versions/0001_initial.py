"""initial schema

Revision ID: 0001_initial
Revises:
Create Date: 2026-05-03 17:00:00
"""

from alembic import op
import sqlalchemy as sa


revision = "0001_initial"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "users",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("telegram_id", sa.Integer(), nullable=False, unique=True),
        sa.Column("first_name", sa.String(length=255), nullable=True),
        sa.Column("username", sa.String(length=255), nullable=True),
        sa.Column("is_premium", sa.Boolean(), nullable=False, server_default=sa.text("0")),
        sa.Column("premium_type", sa.String(length=32), nullable=True),
        sa.Column("premium_expires_at", sa.DateTime(), nullable=True),
        sa.Column("trial_routes_used", sa.Integer(), nullable=False, server_default=sa.text("0")),
        sa.Column("coins", sa.Integer(), nullable=False, server_default=sa.text("0")),
        sa.Column("created_at", sa.DateTime(), nullable=False),
    )
    op.create_index("ix_users_id", "users", ["id"])
    op.create_index("ix_users_telegram_id", "users", ["telegram_id"])

    op.create_table(
        "family_groups",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("owner_telegram_id", sa.Integer(), nullable=False, unique=True),
        sa.Column("member_ids", sa.JSON(), nullable=False),
        sa.Column("invite_code", sa.String(length=64), nullable=False, unique=True),
        sa.Column("active_route_id", sa.Integer(), nullable=True),
        sa.Column("created_at", sa.DateTime(), nullable=False),
    )
    op.create_index("ix_family_groups_id", "family_groups", ["id"])
    op.create_index("ix_family_groups_owner_telegram_id", "family_groups", ["owner_telegram_id"])
    op.create_index("ix_family_groups_invite_code", "family_groups", ["invite_code"])

    op.create_table(
        "routes",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("user_id", sa.Integer(), sa.ForeignKey("users.id"), nullable=False),
        sa.Column("from_city", sa.String(length=255), nullable=False),
        sa.Column("to_city", sa.String(length=255), nullable=False),
        sa.Column("variant", sa.String(length=32), nullable=False),
        sa.Column("timeline", sa.JSON(), nullable=False),
        sa.Column("hotels", sa.JSON(), nullable=False),
        sa.Column("current_location_index", sa.Integer(), nullable=False, server_default=sa.text("0")),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.text("0")),
        sa.Column("created_at", sa.DateTime(), nullable=False),
    )
    op.create_index("ix_routes_id", "routes", ["id"])
    op.create_index("ix_routes_user_id", "routes", ["user_id"])

    op.create_table(
        "visited_places",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("user_id", sa.Integer(), sa.ForeignKey("users.id"), nullable=False),
        sa.Column("place_name", sa.String(length=255), nullable=False),
        sa.Column("city", sa.String(length=255), nullable=False),
        sa.Column("visited_at", sa.DateTime(), nullable=False),
    )
    op.create_index("ix_visited_places_id", "visited_places", ["id"])
    op.create_index("ix_visited_places_user_id", "visited_places", ["user_id"])

    op.create_table(
        "tracking_sessions",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("group_id", sa.Integer(), sa.ForeignKey("family_groups.id"), nullable=False),
        sa.Column("user_telegram_id", sa.Integer(), nullable=False),
        sa.Column("last_lat", sa.Float(), nullable=False),
        sa.Column("last_lon", sa.Float(), nullable=False),
        sa.Column("last_update", sa.DateTime(), nullable=False),
    )
    op.create_index("ix_tracking_sessions_id", "tracking_sessions", ["id"])
    op.create_index("ix_tracking_sessions_group_id", "tracking_sessions", ["group_id"])
    op.create_index("ix_tracking_sessions_user_telegram_id", "tracking_sessions", ["user_telegram_id"])

    op.create_table(
        "subscriptions",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("user_id", sa.Integer(), sa.ForeignKey("users.id"), nullable=False),
        sa.Column("payment_id", sa.String(length=255), nullable=False, unique=True),
        sa.Column("amount", sa.Integer(), nullable=False),
        sa.Column("status", sa.String(length=64), nullable=False),
        sa.Column("expires_at", sa.DateTime(), nullable=False),
    )
    op.create_index("ix_subscriptions_id", "subscriptions", ["id"])
    op.create_index("ix_subscriptions_user_id", "subscriptions", ["user_id"])
    op.create_index("ix_subscriptions_payment_id", "subscriptions", ["payment_id"])


def downgrade() -> None:
    op.drop_index("ix_subscriptions_payment_id", table_name="subscriptions")
    op.drop_index("ix_subscriptions_user_id", table_name="subscriptions")
    op.drop_index("ix_subscriptions_id", table_name="subscriptions")
    op.drop_table("subscriptions")

    op.drop_index("ix_tracking_sessions_user_telegram_id", table_name="tracking_sessions")
    op.drop_index("ix_tracking_sessions_group_id", table_name="tracking_sessions")
    op.drop_index("ix_tracking_sessions_id", table_name="tracking_sessions")
    op.drop_table("tracking_sessions")

    op.drop_index("ix_visited_places_user_id", table_name="visited_places")
    op.drop_index("ix_visited_places_id", table_name="visited_places")
    op.drop_table("visited_places")

    op.drop_index("ix_routes_user_id", table_name="routes")
    op.drop_index("ix_routes_id", table_name="routes")
    op.drop_table("routes")

    op.drop_index("ix_family_groups_invite_code", table_name="family_groups")
    op.drop_index("ix_family_groups_owner_telegram_id", table_name="family_groups")
    op.drop_index("ix_family_groups_id", table_name="family_groups")
    op.drop_table("family_groups")

    op.drop_index("ix_users_telegram_id", table_name="users")
    op.drop_index("ix_users_id", table_name="users")
    op.drop_table("users")
