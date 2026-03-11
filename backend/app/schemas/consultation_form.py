from typing import Optional

from pydantic import BaseModel


class ConsultationFormBase(BaseModel):
    patient_id: int
    custom_name: Optional[str] = None
    date: str
    symptoms: Optional[str] = None
    vital_signs: Optional[str] = None
    assessment: Optional[str] = None
    plan: Optional[str] = None


class ConsultationFormResponse(ConsultationFormBase):
    id: int
    created_at: str
    updated_at: str

    class Config:
        from_attributes = True
