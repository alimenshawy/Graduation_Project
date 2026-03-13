from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession # Alchemy async engine and session management
from app.core.config import settings                                                      # Access to database configuration

engine = create_async_engine(settings.DATABASE_URL, echo=True)

SessionLocal = async_sessionmaker(
    bind=engine, class_=AsyncSession, expire_on_commit=False
)

async def get_db():
    async with SessionLocal() as session:
        yield session
