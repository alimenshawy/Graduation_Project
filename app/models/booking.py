import enum                                                         # Built-in enumeration support
from sqlalchemy import Column, Integer, String, Enum, ForeignKey, DateTime # SQLAlchemy column types and constraints
from sqlalchemy.orm import relationship                                # SQLAlchemy relationship mapping
from app.db.base import Base                                           # Base class for declarative models
from datetime import datetime, timezone                                # Date and time utilities

class BookingStatus(str, enum.Enum):
    pending = "pending"
    confirmed = "confirmed"
    cancelled = "cancelled"

class PaymentStatus(str, enum.Enum):
    pending = "pending"
    paid = "paid"
    failed = "failed"

class Booking(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    boat_id = Column(Integer, ForeignKey("boats.id"), nullable=False)
    departure_station = Column(String, nullable=False)
    destination_station = Column(String, nullable=False)
    booking_date = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False)
    status = Column(Enum(BookingStatus), default=BookingStatus.pending, nullable=False)
    payment_status = Column(Enum(PaymentStatus), default=PaymentStatus.pending, nullable=False)

    user = relationship("User", backref="bookings")
    boat = relationship("Boat", backref="bookings")

class Payment(Base):
    __tablename__ = "payments"

    id = Column(Integer, primary_key=True, index=True)
    booking_id = Column(Integer, ForeignKey("bookings.id"), nullable=False, unique=True)
    amount = Column(Integer, nullable=False) # Store in cents
    status = Column(Enum(PaymentStatus), default=PaymentStatus.pending, nullable=False)
    transaction_id = Column(String, unique=True, index=True, nullable=True)

    booking = relationship("Booking", backref="payment")
