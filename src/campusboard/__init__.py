# Description: Create the Flask app and connect its shared extensions.
# Author: Soul Martin (US1, US2); Pete Dives (posts blueprint, US3/US4);
# Author: Caine Mayhew (comments blueprint, US5/6)

import os

import click
from flask import Flask
from sqlalchemy.engine import URL

from .extensions import csrf, db, login_manager


def database_url():
    """Build a PostgreSQL URL that handles special-character passwords."""
    supplied_url = os.environ.get("DATABASE_URL")
    if supplied_url:
        if supplied_url.startswith("postgresql://"):
            return supplied_url.replace(
                "postgresql://", "postgresql+psycopg://", 1
            )
        if supplied_url.startswith("postgres://"):
            return supplied_url.replace(
                "postgres://", "postgresql+psycopg://", 1
            )
        return supplied_url

    password = os.environ.get("POSTGRES_PASSWORD")
    if not password:
        return None
    return URL.create(
        "postgresql+psycopg",
        username=os.environ.get("POSTGRES_USER", "campusboard"),
        password=password,
        host=os.environ.get("POSTGRES_HOST", "db"),
        port=int(os.environ.get("POSTGRES_PORT", "5432")),
        database=os.environ.get("POSTGRES_DB", "campusboard"),
    )


def create_app(test_config=None):
    """Configure an application instance for the web server or tests."""
    app = Flask(__name__)
    app.config.from_mapping(
        SECRET_KEY=os.environ.get("SECRET_KEY"),
        TEACHER_ACCESS_CODE=os.environ.get("TEACHER_ACCESS_CODE", ""),
        SQLALCHEMY_DATABASE_URI=database_url(),
        SQLALCHEMY_TRACK_MODIFICATIONS=False,
        SQLALCHEMY_ENGINE_OPTIONS={
            "pool_pre_ping": True, "hide_parameters": True
        },
        MAX_CONTENT_LENGTH=64 * 1024,
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SAMESITE="Lax",
        SESSION_COOKIE_SECURE=os.environ.get("SESSION_COOKIE_SECURE") == "1",
    )
    if test_config is not None:
        app.config.update(test_config)
    if not app.config["SECRET_KEY"]:
        raise RuntimeError("Set SECRET_KEY before starting CampusBoard.")
    if not app.config["SQLALCHEMY_DATABASE_URI"]:
        raise RuntimeError("Configure a PostgreSQL database before starting.")

    db.init_app(app)
    login_manager.init_app(app)
    csrf.init_app(app)

    # Import models before init-db so SQLAlchemy knows about their tables.
    from . import models  # noqa: F401
    from .auth import bp as auth_bp
    from .main import bp as main_bp
    from .posts import bp as posts_bp
    from .comments import bp as comments_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(posts_bp)
    app.register_blueprint(comments_bp)

    @app.cli.command("init-db")
    def init_db():
        """Create missing tables without removing existing data."""
        db.create_all()
        click.echo("Database tables are ready.")

    return app
