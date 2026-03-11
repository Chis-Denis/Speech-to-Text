from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship

from app.entities.base import Base


class Doctor(Base):
    __tablename__ = "doctors"

    id = Column(Integer, primary_key=True, autoincrement=True)
    username = Column(String, unique=True, nullable=False)
    password_hash = Column(String, nullable=False)
    created_at = Column(String, nullable=False)
    updated_at = Column(String, nullable=False)

    patients = relationship("Patient", back_populates="doctor", cascade="all, delete-orphan")
