# app/database.py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from config import get_settings

settings = get_settings()

# create_engine = Django's database connection setup
# connect_args is SQLite-specific — allows multiple threads to share one connection
engine = create_engine(
    settings.database_url,
    connect_args={"check_same_thread": False}
)

# sessionmaker = Django's database cursor, but smarter
# Each request gets its own session, closed when the request ends
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class all models will inherit from — like Django's models.Model
class Base(DeclarativeBase):
    pass


def create_tables():
    # Creates all tables for models that inherit from Base
    # Equivalent to `manage.py migrate` but without migration files
    # We'll replace this with Alembic later
    Base.metadata.create_all(bind=engine)


def get_db():
    # Dependency that gives each request its own DB session
    # then closes it automatically — like Django's request/response DB handling
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
