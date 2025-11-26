import logging
from typing import List, Optional

from sqlalchemy.ext.asyncio import AsyncSession
from datetime import datetime, timezone

from .. import schemas
from ..orm import User, GitHubUserRole
from .repository import UserRepository
from sqlalchemy.exc import IntegrityError

logger = logging.getLogger(__name__)


class UserService:
    def __init__(self, session: AsyncSession):
        self.repo = UserRepository(session)

    async def list_users(self) -> List[dict]:
        rows = await self.repo.list()
        return [r.to_dict() for r in rows]

    async def get_user(self, user_id: int) -> Optional[dict]:
        u = await self.repo.get(user_id)
        return u.to_dict() if u else None

    async def create_user(self, payload: schemas.UserCreate) -> dict:
        existing = await self.repo.get_by_login(payload.login)
        if existing:
            raise ValueError("User with this login already exists")

        try:
            role = GitHubUserRole(payload.role)
        except Exception:
            raise ValueError("Invalid role")

        obj = User(
            login=payload.login,
            role=role,
            last_reacted=payload.last_reacted or datetime.now(timezone.utc),
            reactions=payload.reactions.model_dump() if payload.reactions else {},
        )

        try:
            created = await self.repo.create(obj)
        except IntegrityError as e:
            logger.exception("DB integrity error creating user")
            raise ValueError("Unable to create user due to database constraint") from e

        return created.to_dict()

    async def update_user(
        self, user_id: int, payload: schemas.UserUpdate
    ) -> Optional[dict]:
        obj = await self.repo.get(user_id)
        if not obj:
            logger.info(f"User with id {user_id} not found")
            return None
        data = payload.model_dump(exclude_unset=True)
        if "role" in data:
            try:
                obj.role = GitHubUserRole(data["role"])
            except Exception:
                raise ValueError("Invalid role")
        if "login" in data:
            obj.login = data["login"]
        if "last_reacted" in data:
            obj.last_reacted = data["last_reacted"]
        if "reactions" in data:
            obj.reactions = data["reactions"]
        updated = await self.repo.update(obj)
        return updated.to_dict()

    async def delete_user(self, user_id: int) -> bool:
        obj = await self.repo.get(user_id)
        if not obj:
            logger.info(f"User with id {user_id} not found")
            return False
        await self.repo.delete(obj)
        return True
