import os, sys
from alembic import context
from sqlalchemy import engine_from_config, pool

# Add project root (/app) to sys.path so "from app import ..." works
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app.database import Base  # now resolves
target_metadata = Base.metadata

config = context.config

def _url():
    url = os.getenv("DATABASE_URL")
    if not url:
        from app.database import _build_url_from_parts
        url = _build_url_from_parts()
    return url

def run_migrations_offline():
    context.configure(url=_url(), target_metadata=target_metadata, literal_binds=True)
    with context.begin_transaction():
        context.run_migrations()

def run_migrations_online():
    connectable = engine_from_config(
        {"sqlalchemy.url": _url()},
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )
    with connectable.connect() as connection:
        context.configure(connection=connection, target_metadata=target_metadata)
        with context.begin_transaction():
            context.run_migrations()

if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
