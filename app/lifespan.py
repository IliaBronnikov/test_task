from contextlib import asynccontextmanager
import logging
from .logging_config import setup_logging
from .database import get_engine
from .orm import Base


@asynccontextmanager
async def lifespan(app):

    setup_logging()
    logging.getLogger(__name__).info(
        "Starting application and initializing DB (lifespan)"
    )
    engine = get_engine()
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
