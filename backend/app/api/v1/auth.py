from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.ext.asyncio import AsyncSession

from app.dependencies.database import get_db

from app.repositories.user_repository import UserRepository

from app.services.auth_service import AuthService

from app.schemas.auth import RegisterRequest

from app.schemas.user import UserResponse

from app.dependencies.auth import get_current_user
from app.models.user import User

from app.schemas.login import LoginRequest
from app.schemas.login import TokenResponse

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"],
)


@router.post(
    "/register",
    response_model=UserResponse,
)
async def register(
    request: RegisterRequest,
    db: AsyncSession = Depends(get_db),
):

    repository = UserRepository(db)

    service = AuthService(repository)

    return await service.register(
        request.name,
        request.email,
        request.password,
    )

@router.post(
    "/login",
    response_model=TokenResponse,
)
async def login(
    request: LoginRequest,
    db: AsyncSession = Depends(get_db),
):
    repository = UserRepository(db)
    service = AuthService(repository)

    return await service.login(
        request.email,
        request.password,
    )

@router.get("/me")
async def me(
    current_user: User = Depends(
        get_current_user
    ),
):
    return current_user