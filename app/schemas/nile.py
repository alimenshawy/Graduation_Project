from pydantic import BaseModel, ConfigDict                            # Pydantic models for data validation
from typing import Optional, List                                      # Type hinting for complex data structures

class StationBase(BaseModel):
    name: str
    description: Optional[str] = None
    lat: float
    long: float

class StationCreate(StationBase):
    pass

class Station(StationBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

class MonumentBase(BaseModel):
    name: str
    description: Optional[str] = None
    lat: float
    long: float
    station_id: Optional[int] = None

class MonumentCreate(MonumentBase):
    pass

class Monument(MonumentBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

class ResourceBase(BaseModel):
    title: str
    content: str

class ResourceCreate(ResourceBase):
    pass

class Resource(ResourceBase):
    id: int
    model_config = ConfigDict(from_attributes=True)
