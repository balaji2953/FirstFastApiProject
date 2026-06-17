# app/models.py
from sqlalchemy import Integer, String, Boolean, Column
from app.database import Base


class User(Base):
    __tablename__ = "users"  # Django sets this automatically, SQLAlchemy needs it explicit

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    is_active = Column(Boolean, default=True)
