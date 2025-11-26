import pytest

from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker

import asyncio
import time
import psycopg
from urllib.parse import urlparse
from typing import AsyncGenerator, Optional

from app.app import app, get_db
from app.orm import Base
from app.settings import settings


@pytest.fixture
async def db_engine() -> AsyncGenerator:
    """Create an async engine pointing either to a temporary Postgres test database
    or to an in-memory SQLite DB as a fallback.

    The fixture creates the test database (if Postgres is reachable), runs
    Base.metadata.create_all on it, yields the engine, then drops tables and
    the temporary database on teardown.
    """
    engine = None
    test_db_name: Optional[str] = None
    pg_conn_info = {}

    try:
        engine = create_async_engine(settings.db_url, echo=False)
        async with engine.connect() as conn:

            await conn.execute("SELECT 1")
        use_postgres = True
    except Exception:
        use_postgres = False
        if engine is not None:
            await engine.dispose()
        engine = create_async_engine("sqlite+aiosqlite:///:memory:", echo=False)

    if use_postgres:
        parsed = urlparse(settings.db_url)
        user = parsed.username or "postgres"
        password = parsed.password or ""
        host = parsed.hostname or "localhost"
        port = parsed.port or 5432

        pg_conn_info = dict(user=user, password=password, host=host, port=port)
        test_db_name = f"foundever_test_{int(time.time())}"

        def _create_db():
            with psycopg.connect(dbname="postgres", **pg_conn_info) as conn:
                conn.autocommit = True
                with conn.cursor() as cur:
                    cur.execute(f"CREATE DATABASE {test_db_name};")

        loop = asyncio.get_running_loop()
        await loop.run_in_executor(None, _create_db)

        base = settings.db_url.rsplit("/", 1)[0]
        test_url = f"{base}/{test_db_name}"
        await engine.dispose()
        engine = create_async_engine(test_url, echo=False)

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    yield engine

    try:
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.drop_all)
    except Exception:
        pass

    await engine.dispose()

    if test_db_name:

        def _drop_db():
            with psycopg.connect(dbname="postgres", **pg_conn_info) as conn:
                conn.autocommit = True
                with conn.cursor() as cur:
                    cur.execute(
                        "SELECT pg_terminate_backend(pid) FROM pg_stat_activity WHERE datname=%s;",
                        (test_db_name,),
                    )
                    cur.execute(f"DROP DATABASE IF EXISTS {test_db_name};")

        loop = asyncio.get_running_loop()
        await loop.run_in_executor(None, _drop_db)


@pytest.fixture
async def client(db_engine):
    """Provide an httpx AsyncClient that talks to the FastAPI app in-process
    and ensure the app's DB dependency yields sessions from the test engine.
    """
    async_session = sessionmaker(db_engine, class_=AsyncSession, expire_on_commit=False)

    async def _get_db():
        async with async_session() as s:
            yield s

    from app.users import router as users_router

    app.dependency_overrides[get_db] = _get_db
    if hasattr(users_router, "get_db"):
        app.dependency_overrides[users_router.get_db] = _get_db

    from httpx import AsyncClient, ASGITransport

    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        yield ac
