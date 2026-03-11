from sqlalchemy import Column, Integer, String, Text, ForeignKey
from sqlalchemy.orm import relationship

from app.entities.base import Base


class ConsultationForm(Base):
    __tablename__ = "consultation_forms"

    id = Column(Integer, primary_key=True, autoincrement=True)
    patient_id = Column(Integer, ForeignKey("patients.id"), nullable=False)
    custom_name = Column(String)
    date = Column(String)
    symptoms = Column(Text)
    vital_signs = Column(Text)
    assessment = Column(Text)
    plan = Column(Text)
    created_at = Column(String, nullable=False)
    updated_at = Column(String, nullable=False)

    patient = relationship("Patient", back_populates="consultation_forms")
