from typing import Any, List                                          # Type hinting for code clarity
from fastapi import APIRouter, Depends, HTTPException, status          # FastAPI utilities for routing and responses
from sqlalchemy.ext.asyncio import AsyncSession                        # Asynchronous database session for SQLAlchemy
from sqlalchemy.future import select                                   # SQLAlchemy 2.0 style selection queries

from app.api.dependencies import get_db, get_current_user, get_current_sailor, get_current_admin # Common dependencies
from app.models.boat import Boat, BoatStatus                           # Boat database model and status enums
from app.models.user import User                                       # User database model
from app.schemas.boat import Boat as BoatSchema, BoatCreate, BoatUpdate # Pydantic schemas for boat data

router = APIRouter()

@router.get("/", response_model=List[BoatSchema])
async def read_boats(
    skip: int = 0, limit: int = 100, db: AsyncSession = Depends(get_db)
) -> Any:
    """Retrieve approved boats."""
    stmt = select(Boat).where(Boat.status == BoatStatus.approved).offset(skip).limit(limit)
    result = await db.execute(stmt)
    boats = result.scalars().all()
    return boats

@router.post("/", response_model=BoatSchema, status_code=status.HTTP_201_CREATED)
async def create_boat(
    *,
    db: AsyncSession = Depends(get_db),
    boat_in: BoatCreate,
    current_user: User = Depends(get_current_sailor),
) -> Any:
    """Create new boat (Sailor/Admin)."""
    boat = Boat(
        name=boat_in.name,
        description=boat_in.description,
        capacity=boat_in.capacity,
        owner_id=current_user.id,
        status=BoatStatus.pending
    )
    db.add(boat)
    await db.commit()
    await db.refresh(boat)
    return boat

@router.put("/{boat_id}/approve", response_model=BoatSchema)
async def approve_boat(
    *,
    db: AsyncSession = Depends(get_db),
    boat_id: int,
    current_user: User = Depends(get_current_admin),
) -> Any:
    """Approve a boat (Admin only)."""
    stmt = select(Boat).where(Boat.id == boat_id)
    result = await db.execute(stmt)
    boat = result.scalars().first()
    if not boat:
        raise HTTPException(status_code=404, detail="Boat not found")
    
    boat.status = BoatStatus.approved
    db.add(boat)
    await db.commit()
    await db.refresh(boat)
    return boat

@router.put("/{boat_id}/reject", response_model=BoatSchema)
async def reject_boat(
    *,
    db: AsyncSession = Depends(get_db),
    boat_id: int,
    current_user: User = Depends(get_current_admin),
) -> Any:
    """Reject a boat (Admin only)."""
    stmt = select(Boat).where(Boat.id == boat_id)
    result = await db.execute(stmt)
    boat = result.scalars().first()
    if not boat:
        raise HTTPException(status_code=404, detail="Boat not found")
    
    boat.status = BoatStatus.rejected
    db.add(boat)
    await db.commit()
    await db.refresh(boat)
    return boat
