from typing import Any, List                                        # Type hinting for code clarity
from fastapi import APIRouter, Depends                               # FastAPI utilities for routing and dependency injection
from sqlalchemy.ext.asyncio import AsyncSession                      # Asynchronous database session for SQLAlchemy
from sqlalchemy.future import select                                 # SQLAlchemy 2.0 style selection queries

from app.api.dependencies import get_db                              # Database session dependency
from app.models.nile import Station, Monument, Resource              # Database models for Nile-related data
from app.schemas.nile import Station as StationSchema, Monument as MonumentSchema, Resource as ResourceSchema # Pydantic schemas

router = APIRouter()

@router.get("/stations", response_model=List[StationSchema])
async def read_stations(
    skip: int = 0, limit: int = 100, db: AsyncSession = Depends(get_db)
) -> Any:
    stmt = select(Station).offset(skip).limit(limit)
    result = await db.execute(stmt)
    return result.scalars().all()

@router.get("/monuments", response_model=List[MonumentSchema])
async def read_monuments(
    skip: int = 0, limit: int = 100, db: AsyncSession = Depends(get_db)
) -> Any:
    stmt = select(Monument).offset(skip).limit(limit)
    result = await db.execute(stmt)
    return result.scalars().all()

@router.get("/resources", response_model=List[ResourceSchema])
async def read_resources(
    skip: int = 0, limit: int = 100, db: AsyncSession = Depends(get_db)
) -> Any:
    stmt = select(Resource).offset(skip).limit(limit)
    result = await db.execute(stmt)
    return result.scalars().all()
