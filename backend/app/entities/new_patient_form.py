from sqlalchemy import Column, Integer, String, Text, ForeignKey
from sqlalchemy.orm import relationship

from app.entities.base import Base


class NewPatientForm(Base):
    __tablename__ = "new_patient_forms"

    id = Column(Integer, primary_key=True, autoincrement=True)
    patient_id = Column(Integer, ForeignKey("patients.id"), nullable=False)
    custom_name = Column(String)
    date = Column(String)
    patient_name = Column(String)
    date_of_birth = Column(String)
    gender = Column(String)
    contact_info = Column(Text)
    chief_complaint = Column(Text)
    present_illness = Column(Text)
    past_medical_history = Column(Text)
    medications = Column(Text)
    allergies = Column(Text)
    family_history = Column(Text)
    social_history = Column(Text)
    vital_signs = Column(Text)
    physical_exam = Column(Text)
    assessment = Column(Text)
    plan = Column(Text)
    follow_up = Column(Text)
    created_at = Column(String, nullable=False)
    updated_at = Column(String, nullable=False)

    patient = relationship("Patient", back_populates="new_patient_forms")
