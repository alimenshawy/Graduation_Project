from pydantic import BaseModel, ConfigDict                            # Pydantic models for data validation
from datetime import datetime                                          # Date and time handling

class GPSLogBase(BaseModel):
    boat_id: int
    latitude: float
    longitude: float

class GPSLogCreate(GPSLogBase):
    pass

class GPSLog(GPSLogBase):
    id: int
    timestamp: datetime
    model_config = ConfigDict(from_attributes=True)
