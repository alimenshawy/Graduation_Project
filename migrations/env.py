import asyncio                                                      # Support for asynchronous programming
from logging.config import fileConfig                                # Logging configuration from file

from sqlalchemy import pool                                          # SQLAlchemy connection pooling
from sqlalchemy.ext.asyncio import async_engine_from_config          # Asynchronous engine creation from config
from sqlalchemy.engine import Connection                              # SQLAlchemy synchronous connection interface

from alembic import context                                          # Alembic migration context

# alembic config object
config = context.config

# Interpret the config file for Python logging.
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# Add our models metadata
from app.core.config import settings                                 # Global application settings
from app.db.base import Base                                           # Base class for declarative models
import app.models                                                    # Import models to ensure they are registered

target_metadata = Base.metadata
config.set_main_option("sqlalchemy.url", settings.DATABASE_URL)

def run_migrations_offline() -> None:
    """Run migrations in 'offline' mode."""
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()

def do_run_migrations(connection: Connection) -> None:
    context.configure(connection=connection, target_metadata=target_metadata)
    with context.begin_transaction():
        context.run_migrations()

async def run_async_migrations() -> None:
    """In this scenario we need to create an Engine
    and associate a connection with the context."""
    connectable = async_engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    async with connectable.connect() as connection:
        await connection.run_sync(do_run_migrations)

    await connectable.dispose()

def run_migrations_online() -> None:
    """Run migrations in 'online' mode."""
    asyncio.run(run_async_migrations())

if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
