from app.models import user
from fastapi import HTTPException

from app.core.security import hash_password
from app.models.user import User
from app.repositories.user_repository import UserRepository
from app.core.security import verify_password
from app.core.security import create_access_token


class AuthService:

    def __init__(
        self,
        repository: UserRepository,
    ):
        self.repository = repository

    async def register(
        self,
        name: str,
        email: str,
        password: str,
    ):

        existing = await self.repository.get_by_email(
            email
        )

        if existing:

            raise HTTPException(
                status_code=400,
                detail="Email already registered",
            )

        user = User(
            name=name,
            email=email,
            hashed_password=hash_password(password),
        )

        return await self.repository.create(
            user
        )

    async def login(
        self,
        email: str,
        password: str,
    ):

        user = await self.repository.get_by_email(email)

        if not user:
            raise HTTPException(
            status_code=401,
            detail="Invalid credentials",
        )

        if not verify_password(
            password,
            user.hashed_password,
        ):
            raise HTTPException(
                status_code=401,
                detail="Invalid credentials",
            )

        token = create_access_token(user.id)

        return {
            "access_token": token,
            "token_type": "bearer",
        }