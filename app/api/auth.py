from datetime import timedelta                                      # Support for time-based operations (token expiry)
from typing import Any                                               # Type hinting for code clarity
from fastapi import APIRouter, Depends, HTTPException, status        # FastAPI utilities for routing, dependency injection, and errors
from fastapi.security import OAuth2PasswordRequestForm               # Form data handling for OAuth2 password login
from sqlalchemy.ext.asyncio import AsyncSession                      # Asynchronous database session for SQLAlchemy
from sqlalchemy.future import select                                 # SQLAlchemy 2.0 style selection queries

from app.api.dependencies import get_db, get_current_user            # Common dependencies for database and authentication
from app.core.config import settings                                 # Access to application settings
from app.core.security import create_access_token, get_password_hash, verify_password # Security utilities for JWTs and passwords
from app.models.user import User, UserRole                           # User database model and role enums
from app.schemas.user import User as UserSchema                      # Pydantic schema for user responses
from app.schemas.user import UserCreate                              # Pydantic schema for user registration data

router = APIRouter()

@router.post("/signup", response_model=UserSchema, status_code=status.HTTP_201_CREATED)
async def signup(
    user_in: UserCreate, db: AsyncSession = Depends(get_db)
) -> Any:
    # Check if user exists
    stmt = select(User).where(User.email == user_in.email)
    result = await db.execute(stmt)
    user = result.scalars().first()
    if user:
        raise HTTPException(
            status_code=400,
            detail="The user with this user name already exists in the system.",
        )
    
    # Create new user
    user = User(
        email=user_in.email,
        full_name=user_in.full_name,
        phone_number=user_in.phone_number,
        hashed_password=get_password_hash(user_in.password),
        role=UserRole.user,
    )
    db.add(user)
    await db.commit()
    await db.refresh(user)
    return user

@router.post("/login")
async def login_access_token(
    db: AsyncSession = Depends(get_db),
    form_data: OAuth2PasswordRequestForm = Depends()
) -> Any:
    stmt = select(User).where(User.email == form_data.username)
    result = await db.execute(stmt)
    user = result.scalars().first()
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(status_code=400, detail="Incorrect email or password")
    elif not user.is_active:
        raise HTTPException(status_code=400, detail="Inactive user")
    
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    return {
        "access_token": create_access_token(
            user.id, expires_delta=access_token_expires
        ),
        "token_type": "bearer",
    }

@router.get("/me", response_model=UserSchema)
async def read_user_me(
    current_user: User = Depends(get_current_user)
) -> Any:
    return current_user
