from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.schema.crud_pydantic import UserCreate, UserResponse
from app.services.post_service.post_service import create_user, get_users

router = APIRouter()

@router.post("/", response_model=UserResponse)
async def create_user_route(
    user: UserCreate,
    db: AsyncSession = Depends(get_db)
):
    return await create_user(db, user)

@router.get("/", response_model=list[UserResponse])
async def list_users_route(
    db: AsyncSession = Depends(get_db)
):
    return await get_users(db)
