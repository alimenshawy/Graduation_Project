from pydantic import BaseModel, ConfigDict                            # Pydantic models for data validation
from typing import Optional                                            # Type hinting for optional fields
from app.models.boat import BoatStatus                                 # Boat status enum from models

# Shared
class BoatBase(BaseModel):
    name: str
    description: Optional[str] = None
    capacity: int

# Create
class BoatCreate(BoatBase):
    pass

# Update
class BoatUpdate(BoatBase):
    name: Optional[str] = None
    capacity: Optional[int] = None

# Response / DB
class BoatInDBBase(BoatBase):
    id: int
    owner_id: int
    status: BoatStatus
    current_lat: Optional[float] = None
    current_long: Optional[float] = None

    model_config = ConfigDict(from_attributes=True)

class Boat(BoatInDBBase):
    pass
