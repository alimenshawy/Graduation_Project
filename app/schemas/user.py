from pydantic import BaseModel, EmailStr, ConfigDict, field_validator # Pydantic with validation support
from typing import Optional                                            # Type hinting for optional fields
import re                                                              # Regular expressions for validation
from app.models.user import UserRole                                   # User role enum from models

# Shared properties
class UserBase(BaseModel):
    email: EmailStr
    full_name: Optional[str] = None
    phone_number: str                                                  # Exactly 11 digits

    @field_validator("phone_number")
    @classmethod
    def validate_phone(cls, v: str) -> str:
        if not re.match(r"^\d{11}$", v):
            raise ValueError("Phone number must be exactly 11 digits")
        return v

# Properties to receive via API on creation
class UserCreate(UserBase):
    password: str

# Properties to receive via API on update
class UserUpdate(UserBase):
    password: Optional[str] = None

class UserInDBBase(UserBase):
    id: int
    role: UserRole
    is_active: bool

    model_config = ConfigDict(from_attributes=True)

# Additional properties to return via API
class User(UserInDBBase):
    pass

# Additional properties stored in DB
class UserInDB(UserInDBBase):
    hashed_password: str
