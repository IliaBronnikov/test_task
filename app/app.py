"""
FastAPI application entrypoint.
"""

from typing import AsyncGenerator

from fastapi import FastAPI
from sqlalchemy.ext.asyncio import AsyncSession

from .database import async_session
from .lifespan import lifespan
from .users.router import router as users_router


app = FastAPI(
    title="Foundever Interview API",
    version="0.1.0",
    description="API for the Foundever interview assignment (Users CRUD)",
    contact={
        "name": "Foundever Backend Team",
        "email": "vadim.shestopalov@foundever.com",
    },
    license_info={"name": "MIT"},
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url="/redoc",
)


async def get_db() -> AsyncGenerator[AsyncSession, None]:
    async with async_session() as session:
        yield session


@app.get("/")
async def root():
    """
    Heath check endpoint.
    """
    return {"status": "ok"}


app.include_router(
    users_router,
    prefix="/users",
    tags=["users"],
)
