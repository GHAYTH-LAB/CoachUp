"""SQLAlchemy database engine, session factory, and FastAPI dependency."""

from __future__ import annotations

from collections.abc import Generator
from functools import lru_cache

from sqlalchemy import create_engine
from sqlalchemy.engine import Engine
from sqlalchemy.orm import Session, sessionmaker

if __package__ and __package__.startswith("backend."):
    from ..models.Base import Base
else:
    from models.Base import Base

if __package__ and __package__.startswith("backend."):
    from ..core.config import get_settings
else:
    from core.config import get_settings


@lru_cache(maxsize=1)
def get_engine() -> Engine:
    """Create the shared engine on first use."""

    database_url = get_settings().require("database_url").database_url
    assert database_url is not None  # require() guarantees this at runtime.
    # SQLAlchemy's plain postgresql:// URL selects psycopg2 by default. Use
    # the installed psycopg 3 driver for common Supabase connection URLs.
    if database_url.startswith("postgres://"):
        database_url = "postgresql+psycopg://" + database_url.removeprefix("postgres://")
    elif database_url.startswith("postgresql://"):
        database_url = "postgresql+psycopg://" + database_url.removeprefix("postgresql://")
    return create_engine(database_url, pool_pre_ping=True)


@lru_cache(maxsize=1)
def get_session_factory() -> sessionmaker[Session]:
    """Return the shared SQLAlchemy session factory."""

    return sessionmaker(bind=get_engine(), autoflush=False, autocommit=False)


def get_db() -> Generator[Session, None, None]:
    """Yield a database session and always close it after the request."""

    session = get_session_factory()()
    try:
        yield session
    finally:
        session.close()
