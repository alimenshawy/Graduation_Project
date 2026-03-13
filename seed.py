import asyncio                                                      # Support for asynchronous programming
import logging                                                      # Standard logging utility
from app.db.session import SessionLocal                                # Local database session factory
from app.models.user import User, UserRole                         # User model and role enums
from app.models.boat import Boat, BoatStatus                           # Boat model and status enums
from app.models.nile import Station, Monument, Resource                # Nile-related database models
from app.core.security import get_password_hash                         # Utilities for password hashing

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

async def seed_data():
    async with SessionLocal() as db:
        # Seed Admin User
        admin = User(
            email="admin@nile.com",
            full_name="Nile Admin",
            phone_number="01234567890",
            hashed_password=get_password_hash("admin#123"),
            role=UserRole.admin
        )
        db.add(admin)
        
        # Seed Sailor User
        sailor = User(
            email="sailor@nile.com",
            full_name="Captain Ahmed",
            phone_number="01234567891",
            hashed_password=get_password_hash("sailor#123"),
            role=UserRole.sailor
        )
        db.add(sailor)
        
        # Seed Normal User
        user = User(
            email="user@nile.com",
            full_name="Tourist John",
            phone_number="01234567892",
            hashed_password=get_password_hash("user#123"),
            role=UserRole.user
        )
        db.add(user)
        
        await db.commit()
        await db.refresh(sailor)
        
        # Seed Boat
        boat = Boat(
            name="Nile Dream 1",
            description="A luxurious boat for beautiful tours.",
            capacity=15,
            owner_id=sailor.id,
            status=BoatStatus.approved,
            current_lat=30.0444,
            current_long=31.2357
        )
        db.add(boat)
        
        # Seed Stations
        station1 = Station(name="Cairo Station", description="Main hub in Cairo.", lat=30.0444, long=31.2357)
        station2 = Station(name="Luxor Station", description="Historic connection.", lat=25.6872, long=32.6396)
        db.add(station1)
        db.add(station2)
        
        await db.commit()
        await db.refresh(station1)
        
        # Seed Monuments
        monument = Monument(
            name="Karnak Temple", 
            description="Ancient Egyptian temple precinct.", 
            lat=25.7188, long=32.6573,
            station_id=station1.id
        )
        db.add(monument)
        
        # Seed Resource
        resource = Resource(
            title="Sailing the Nile",
            content="The Nile is the longest river in the world, essential to ancient and modern Egypt."
        )
        db.add(resource)
        
        await db.commit()
        logger.info("Database successfully seeded.")

if __name__ == "__main__":
    asyncio.run(seed_data())
