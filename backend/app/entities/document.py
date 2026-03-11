from sqlalchemy import Column, Integer, String, Text, ForeignKey
from sqlalchemy.orm import relationship

from app.entities.base import Base


class MedicalDocument(Base):
    __tablename__ = "medical_documents"

    id = Column(Integer, primary_key=True, autoincrement=True)
    patient_id = Column(Integer, ForeignKey("patients.id"), nullable=False)
    patient_name = Column(String)
    document_type = Column(String)
    document_id = Column(String)
    custom_name = Column(String)
    date = Column(String)
    data = Column(Text)
    created_at = Column(String, nullable=False)
    updated_at = Column(String, nullable=False)

    patient = relationship("Patient", back_populates="medical_documents")
