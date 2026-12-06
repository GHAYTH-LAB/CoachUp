"""Shared backend configuration loaded from environment variables."""

from __future__ import annotations

import os
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

from dotenv import load_dotenv


BACKEND_DIR = Path(__file__).resolve().parents[1]

# Load the backend-local file for development. Existing environment variables
# take precedence, which is the expected behavior in Docker and deployment.
load_dotenv(BACKEND_DIR / ".env", override=False)


def _first_set(*names: str) -> str | None:
    for name in names:
        value = os.getenv(name)
        if value:
            return value.strip()
    return None


@dataclass(frozen=True, slots=True)
class Settings:
    """Settings shared by database, Supabase, and other backend modules."""

    supabase_url: str | None
    supabase_secret_key: str | None
    database_url: str | None

    @classmethod
    def from_environment(cls) -> "Settings":
        return cls(
            supabase_url=_first_set("SUPABASE_URL"),
            # SERVICE_ROLE_KEY remains supported for projects using the older
            # Supabase key name. Prefer the current secret-key variable.
            supabase_secret_key=_first_set(
                "SUPABASE_SECRET_KEY", "SUPABASE_SERVICE_ROLE_KEY"
            ),
            database_url=_first_set("DATABASE_URL"),
        )

    def require(self, *names: str) -> "Settings":
        missing = [name for name in names if not getattr(self, name)]
        if missing:
            env_names = {
                "supabase_url": "SUPABASE_URL",
                "supabase_secret_key": "SUPABASE_SECRET_KEY",
                "database_url": "DATABASE_URL",
            }
            expected = ", ".join(env_names.get(name, name.upper()) for name in missing)
            raise RuntimeError(f"Missing required backend environment variable(s): {expected}")
        return self


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Return one cached settings instance for the running process."""

    return Settings.from_environment()
