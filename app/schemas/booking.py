from pydantic import BaseModel, ConfigDict                            # Pydantic models for data validation
from typing import Optional                                            # Type hinting for optional fields
from datetime import datetime                                          # Date and time handling
from app.models.booking import BookingStatus, PaymentStatus            # Booking and Payment status enums

# Shared
class BookingBase(BaseModel):
    departure_station: str
    destination_station: str
    booking_date: Optional[datetime] = None

class BookingCreate(BookingBase):
    boat_id: int

class BookingInDBBase(BookingBase):
    id: int
    user_id: int
    boat_id: int
    status: BookingStatus
    payment_status: PaymentStatus

    model_config = ConfigDict(from_attributes=True)

class Booking(BookingInDBBase):
    pass

class PaymentBase(BaseModel):
    booking_id: int
    amount: int
    
class PaymentCreate(PaymentBase):
    pass

class PaymentInDBBase(PaymentBase):
    id: int
    status: PaymentStatus
    transaction_id: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)

class Payment(PaymentInDBBase):
    pass
