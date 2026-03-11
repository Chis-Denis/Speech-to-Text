from sqlalchemy import Column, Integer, String, Text, ForeignKey
from sqlalchemy.orm import relationship

from app.entities.base import Base


class PrescriptionForm(Base):
    __tablename__ = "prescription_forms"

    id = Column(Integer, primary_key=True, autoincrement=True)
    patient_id = Column(Integer, ForeignKey("patients.id"), nullable=False)
    custom_name = Column(String)
    date = Column(String)
    medications = Column(Text)
    dosage = Column(Text)
    instructions = Column(Text)
    follow_up = Column(Text)
    created_at = Column(String, nullable=False)
    updated_at = Column(String, nullable=False)

    patient = relationship("Patient", back_populates="prescription_forms")
