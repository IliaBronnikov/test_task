from typing import List, AsyncGenerator

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.users import schemas
from app.users.service import UserService
from app.database import async_session


async def get_db() -> AsyncGenerator[AsyncSession, None]:
    async with async_session() as session:
        yield session


router = APIRouter()


async def get_user_service(db: AsyncSession = Depends(get_db)):
    return UserService(db)


@router.get("", response_model=List[schemas.UserOut])
async def list_users(service: UserService = Depends(get_user_service)):
    return await service.list_users()


@router.get("/{user_id}", response_model=schemas.UserOut)
async def get_user(user_id: int, service: UserService = Depends(get_user_service)):
    user = await service.get_user(user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="User not found"
        )
    return user


@router.post("", response_model=schemas.UserOut, status_code=status.HTTP_201_CREATED)
async def create_user(
    payload: schemas.UserCreate, service: UserService = Depends(get_user_service)
):
    try:
        return await service.create_user(payload)
    except ValueError as e:
        msg = str(e)
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=msg)


@router.put("/{user_id}", response_model=schemas.UserOut)
async def update_user(
    user_id: int,
    payload: schemas.UserUpdate,
    service: UserService = Depends(get_user_service),
):
    user = await service.update_user(user_id, payload)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="User not found"
        )
    return user


@router.delete("/{user_id}")
async def delete_user(user_id: int, service: UserService = Depends(get_user_service)):
    ok = await service.delete_user(user_id)
    if not ok:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="User not found"
        )
    return {"status": "deleted", "id": user_id}
