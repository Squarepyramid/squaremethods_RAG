# FOR DATABASE CONNECTIONS

import os
import psycopg2
import psycopg2.extras


def _require_env(key: str) -> str:
    value = os.environ.get(key)
    if not value:
        raise RuntimeError(f"Missing required environment variable: {key}")
    return value


def get_db_connection():
    conn = psycopg2.connect(
        host=_require_env("DB_HOST"),
        port=int(os.environ.get("DB_PORT", "5432")),
        dbname=_require_env("DB_NAME"),
        user=_require_env("DB_USER"),
        password=_require_env("DB_PASSWORD"),
        cursor_factory=psycopg2.extras.RealDictCursor,
        connect_timeout=5,
    )
    return conn