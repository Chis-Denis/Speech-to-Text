import os

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.entities.base import Base

DB_PATH = os.path.join(os.path.dirname(__file__), "..", "medical_records.db")
DATABASE_URL = f"sqlite:///{DB_PATH}"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine)


def init_db():
    import app.entities
    Base.metadata.create_all(bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
