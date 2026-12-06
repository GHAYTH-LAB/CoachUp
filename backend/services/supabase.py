"""Supabase client factory for backend-only operations."""

from __future__ import annotations

from functools import lru_cache

from supabase import Client, create_client

if __package__ and __package__.startswith("backend."):
    from ..core.config import get_settings
else:
    from core.config import get_settings


@lru_cache(maxsize=1)
def get_supabase_client() -> Client:
    """Return a shared Supabase client using the backend secret key."""

    settings = get_settings().require("supabase_url", "supabase_secret_key")
    assert settings.supabase_url is not None
    assert settings.supabase_secret_key is not None
    return create_client(settings.supabase_url, settings.supabase_secret_key)
