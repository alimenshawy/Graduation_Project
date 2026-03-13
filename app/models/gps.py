from sqlalchemy import Column, Integer, Float, ForeignKey, DateTime # SQLAlchemy column types and constraints
from app.db.base import Base                                           # Base class for declarative models
from datetime import datetime, timezone                                # Date and time utilities

class GPSLog(Base):
    __tablename__ = "gps_logs"

    id = Column(Integer, primary_key=True, index=True)
    boat_id = Column(Integer, ForeignKey("boats.id"), nullable=False, index=True)
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    timestamp = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False, index=True)
