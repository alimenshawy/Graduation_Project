from typing import Any, List                                        # Type hinting for code clarity
import uuid                                                        # Support for generating unique identifiers
from fastapi import APIRouter, Depends, HTTPException, status        # FastAPI utilities for routing and responses
from sqlalchemy.ext.asyncio import AsyncSession                      # Asynchronous database session for SQLAlchemy
from sqlalchemy.future import select                                 # SQLAlchemy 2.0 style selection queries

from app.api.dependencies import get_db, get_current_user            # Common dependencies for database and authentication
from app.models.booking import Booking, BookingStatus, Payment, PaymentStatus # Booking and Payment models
from app.models.boat import Boat, BoatStatus                         # Boat model and status enums
from app.models.user import User                                     # User database model
from app.schemas.booking import Booking as BookingSchema, BookingCreate # Pydantic schemas for bookings
from app.schemas.booking import Payment as PaymentSchema, PaymentCreate # Pydantic schemas for payments

router = APIRouter()

@router.post("/", response_model=BookingSchema, status_code=status.HTTP_201_CREATED)
async def create_booking(
    *,
    db: AsyncSession = Depends(get_db),
    booking_in: BookingCreate,
    current_user: User = Depends(get_current_user),
) -> Any:
    """Create a new booking."""
    # Check if boat exists and is approved
    stmt = select(Boat).where(Boat.id == booking_in.boat_id)
    result = await db.execute(stmt)
    boat = result.scalars().first()
    if not boat or boat.status != BoatStatus.approved:
        raise HTTPException(status_code=400, detail="Boat not available or not approved")

    booking = Booking(
        user_id=current_user.id,
        boat_id=booking_in.boat_id,
        departure_station=booking_in.departure_station,
        destination_station=booking_in.destination_station,
        status=BookingStatus.pending,
        payment_status=PaymentStatus.pending
    )
    if booking_in.booking_date:
        booking.booking_date = booking_in.booking_date

    db.add(booking)
    await db.commit()
    await db.refresh(booking)
    return booking

@router.get("/my-bookings", response_model=List[BookingSchema])
async def read_my_bookings(
    skip: int = 0, limit: int = 100,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> Any:
    """Get current user bookings."""
    stmt = select(Booking).where(Booking.user_id == current_user.id).offset(skip).limit(limit)
    result = await db.execute(stmt)
    bookings = result.scalars().all()
    return bookings

@router.post("/{booking_id}/pay", response_model=PaymentSchema)
async def simulate_payment(
    *,
    db: AsyncSession = Depends(get_db),
    booking_id: int,
    payment_in: PaymentCreate,
    current_user: User = Depends(get_current_user),
) -> Any:
    """Simulate a successful payment for a booking."""
    stmt = select(Booking).where(Booking.id == booking_id)
    result = await db.execute(stmt)
    booking = result.scalars().first()
    
    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")
    if booking.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to pay for this booking")
    if booking.payment_status == PaymentStatus.paid:
        raise HTTPException(status_code=400, detail="Booking is already paid")

    # Simulate payment processing...
    transaction_id = str(uuid.uuid4())
    
    payment = Payment(
        booking_id=booking.id,
        amount=payment_in.amount,
        status=PaymentStatus.paid,
        transaction_id=transaction_id
    )
    db.add(payment)
    
    booking.payment_status = PaymentStatus.paid
    booking.status = BookingStatus.confirmed
    db.add(booking)
    
    await db.commit()
    await db.refresh(payment)
    return payment
