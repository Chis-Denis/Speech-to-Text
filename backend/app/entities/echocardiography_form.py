from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

from app.entities.base import Base


class EchocardiographyForm(Base):
    __tablename__ = "echocardiography_forms"

    id = Column(Integer, primary_key=True, autoincrement=True)
    patient_id = Column(Integer, ForeignKey("patients.id"), nullable=False)
    custom_name = Column(String)
    date = Column(String)
    aorta_la_inel = Column(String)
    aorta_la_sinusur_levart_sagva = Column(String)
    aorta_ascendenta = Column(String)
    as_value = Column(String)
    ventricul_drept = Column(String)
    atriu_stang = Column(String)
    vd = Column(String)
    created_at = Column(String, nullable=False)
    updated_at = Column(String, nullable=False)

    patient = relationship("Patient", back_populates="echocardiography_forms")
