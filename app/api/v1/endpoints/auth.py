from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_current_user, get_db
from app.models.user import User
from app.schemas.auth import RefreshRequest, TokenResponse
from app.schemas.common import MessageResponse
from app.schemas.user import UserCreate, UserRead
from app.services.auth_service import (
    login_user,
    logout_user,
    refresh_tokens,
    register_user,
)
from fastapi.security import OAuth2PasswordRequestForm

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/signup", response_model=UserRead, summary="Register a new uesr")
async def signup(payload: UserCreate, db: AsyncSession = Depends(get_db)):
    return await register_user(db, payload)


@router.post(
    "/login",
    response_model=TokenResponse,
    summary="Login and receive access/refresh tokens",
)
async def login(
    form_data: OAuth2PasswordRequestForm = Depends(), db: AsyncSession = Depends(get_db)
):
    return await login_user(
        db,
        form_data.username,
        form_data.password,
    )


# async def login(payload: LoginRequest, db: AsyncSession =
# Depends(get_db)):
#     return await login_user(db, payload.email, payload.password)


@router.post("/refresh", response_model=TokenResponse, summary="Refresh tokens")
async def refresh(payload: RefreshRequest, db: AsyncSession = Depends(get_db)):
    return await refresh_tokens(db, payload.refresh_token)


@router.post(
    "/logout", response_model=MessageResponse, summary="Logout and revoke refresh token"
)
async def logout(payload: RefreshRequest, db: AsyncSession = Depends(get_db)):
    await logout_user(db, payload.refresh_token)
    return MessageResponse(message="Logged out successfully")


@router.get("/me", response_model=UserRead, summary="Get current authenticated user")
async def me(current_user: User = Depends(get_current_user)):
    return current_user
