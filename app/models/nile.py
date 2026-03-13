from sqlalchemy import Column, Integer, String, Float, ForeignKey # SQLAlchemy column types and constraints
from sqlalchemy.orm import relationship                                # SQLAlchemy relationship mapping
from app.db.base import Base                                           # Base class for declarative models

class Station(Base):
    __tablename__ = "stations"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True, nullable=False)
    description = Column(String)
    lat = Column(Float, nullable=False)
    long = Column(Float, nullable=False)

class Monument(Base):
    __tablename__ = "monuments"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True, nullable=False)
    description = Column(String)
    lat = Column(Float, nullable=False)
    long = Column(Float, nullable=False)
    station_id = Column(Integer, ForeignKey("stations.id"), nullable=True)

    station = relationship("Station", backref="monuments")

class Resource(Base):
    __tablename__ = "resources"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True, nullable=False)
    content = Column(String, nullable=False)
