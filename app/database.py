from sqlalchemy.ext.asyncio import AsyncEngine, create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker

from .settings import settings

POSTGRES_URL = settings.db_url

engine: AsyncEngine = create_async_engine(POSTGRES_URL, echo=False)

async_session = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)


def get_engine() -> AsyncEngine:
    return engine


__all__ = [
    "AsyncEngine",
    "create_async_engine",
    "AsyncSession",
    "async_session",
    "engine",
    "get_engine",
]
