from alembic import context
from sqlalchemy import create_engine

from app.config import DATABASE_URL
from app.database import Base
from app.todos import models as todos_models
from app.users import models as users_models

target_metadata = Base.metadata


def run_migrations_online():
    engine = create_engine(DATABASE_URL)
    with engine.connect() as connection:
        context.configure(connection=connection, target_metadata=target_metadata)
        with context.begin_transaction():
            context.run_migrations()


run_migrations_online()
