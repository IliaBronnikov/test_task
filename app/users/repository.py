from typing import List, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from ..orm import User


class UserRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def list(self) -> List[User]:
        q = await self.session.execute(select(User))
        return q.scalars().all()

    async def get_by_login(self, login: str) -> Optional[User]:
        q = await self.session.execute(select(User).where(User.login == login))
        return q.scalars().first()

    async def get(self, user_id: int) -> Optional[User]:
        return await self.session.get(User, user_id)

    async def create(self, user: User) -> User:
        self.session.add(user)
        await self.session.commit()
        await self.session.refresh(user)
        return user

    async def update(self, user: User) -> User:
        self.session.add(user)
        await self.session.commit()
        await self.session.refresh(user)
        return user

    async def delete(self, user: User) -> None:
        await self.session.delete(user)
        await self.session.commit()
