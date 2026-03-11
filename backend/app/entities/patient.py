from sqlalchemy import Column, Integer, String, Text, ForeignKey
from sqlalchemy.orm import relationship

from app.entities.base import Base


class Patient(Base):
    __tablename__ = "patients"

    id = Column(Integer, primary_key=True, autoincrement=True)
    doctor_id = Column(Integer, ForeignKey("doctors.id"), nullable=False)
    name = Column(String, nullable=False)
    age = Column(Integer)
    gender = Column(String)
    date_of_birth = Column(String)
    phone = Column(String)
    email = Column(String)
    address = Column(String)
    medical_history = Column(Text)
    allergies = Column(Text)
    current_medications = Column(Text)
    blood_type = Column(String)
    insurance_number = Column(String)
    emergency_contact = Column(String)
    created_at = Column(String, nullable=False)
    updated_at = Column(String, nullable=False)

    doctor = relationship("Doctor", back_populates="patients")
    medical_documents = relationship("MedicalDocument", back_populates="patient", cascade="all, delete-orphan")
    medical_reports = relationship("MedicalReport", back_populates="patient", cascade="all, delete-orphan")
    consultation_forms = relationship("ConsultationForm", back_populates="patient", cascade="all, delete-orphan")
    prescription_forms = relationship("PrescriptionForm", back_populates="patient", cascade="all, delete-orphan")
    echocardiography_forms = relationship("EchocardiographyForm", back_populates="patient", cascade="all, delete-orphan")
    new_patient_forms = relationship("NewPatientForm", back_populates="patient", cascade="all, delete-orphan")
