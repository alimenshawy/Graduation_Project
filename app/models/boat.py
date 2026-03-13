import enum                                                         # Built-in enumeration support
from sqlalchemy import Column, Integer, String, Enum, Float, ForeignKey # SQLAlchemy column types and constraints
from sqlalchemy.orm import relationship                                # SQLAlchemy relationship mapping
from app.db.base import Base                                           # Base class for declarative models

class BoatStatus(str, enum.Enum):
    pending = "pending"
    approved = "approved"
    rejected = "rejected"

class Boat(Base):
    __tablename__ = "boats"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True, nullable=False)
    description = Column(String)
    capacity = Column(Integer, nullable=False)
    owner_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    status = Column(Enum(BoatStatus), default=BoatStatus.pending, nullable=False)
    current_lat = Column(Float, nullable=True)
    current_long = Column(Float, nullable=True)

    owner = relationship("User", backref="boats")
