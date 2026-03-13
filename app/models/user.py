import enum                                                         # Built-in enumeration support
from sqlalchemy import Column, Integer, String, Enum, Boolean          # SQLAlchemy column types and constraints
from app.db.base import Base                                           # Base class for declarative models

class UserRole(str, enum.Enum):
    user = "user"
    sailor = "sailor"
    admin = "admin"

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    role = Column(Enum(UserRole), default=UserRole.user, nullable=False)
    phone_number = Column(String(11), nullable=False)                  # User phone number (11 digits)
    is_active = Column(Boolean, default=True)
