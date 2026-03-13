from typing import Generator, AsyncGenerator                      # Type hinting for code clarity
from fastapi import Depends, HTTPException, status                # FastAPI utilities for dependency injection and errors
from fastapi.security import OAuth2PasswordBearer                 # OAuth2 password bearer flow for authentication
from jose import jwt, JWTError                                    # JSON Web Token (JWT) encoding and decoding
from sqlalchemy.ext.asyncio import AsyncSession                    # Asynchronous database session for SQLAlchemy
from sqlalchemy.future import select                               # SQLAlchemy 2.0 style selection queries

from app.core.config import settings                               # Global application settings
from app.db.session import SessionLocal                            # Local database session factory
from app.models.user import User, UserRole                         # User model and role enums
from app.core.security import ALGORITHM                            # Security algorithm setting

oauth2_scheme = OAuth2PasswordBearer(tokenUrl=f"{settings.API_V1_STR}/auth/login")

async def get_db() -> AsyncGenerator[AsyncSession, None]:
    async with SessionLocal() as session:
        yield session

async def get_current_user(
    db: AsyncSession = Depends(get_db), token: str = Depends(oauth2_scheme)
) -> User:
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(
            token, settings.SECRET_KEY, algorithms=[ALGORITHM]
        )
        user_id: str = payload.get("sub")
        if user_id is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception

    stmt = select(User).where(User.id == int(user_id))
    result = await db.execute(stmt)
    user = result.scalars().first()
    
    if user is None:
        raise credentials_exception
    if not user.is_active:
        raise HTTPException(status_code=400, detail="Inactive user")
    return user

async def get_current_active_user(
    current_user: User = Depends(get_current_user),
) -> User:
    return current_user

async def get_current_admin(
    current_user: User = Depends(get_current_user),
) -> User:
    if current_user.role != UserRole.admin:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not enough permissions")
    return current_user

async def get_current_sailor(
    current_user: User = Depends(get_current_user),
) -> User:
    if current_user.role not in [UserRole.sailor, UserRole.admin]:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not enough permissions")
    return current_user
