from sqlalchemy import Column, Integer, String, Text, ForeignKey
from sqlalchemy.orm import relationship

from app.entities.base import Base


class MedicalReport(Base):
    __tablename__ = "medical_reports"

    id = Column(Integer, primary_key=True, autoincrement=True)
    patient_id = Column(Integer, ForeignKey("patients.id"), nullable=False)
    custom_name = Column(String)
    date = Column(String)
    chief_complaint = Column(Text)
    history_of_present_illness = Column(Text)
    physical_examination = Column(Text)
    diagnosis = Column(Text)
    treatment = Column(Text)
    recommendations = Column(Text)
    created_at = Column(String, nullable=False)
    updated_at = Column(String, nullable=False)

    patient = relationship("Patient", back_populates="medical_reports")
