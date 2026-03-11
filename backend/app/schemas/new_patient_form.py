from typing import Optional

from pydantic import BaseModel


class NewPatientFormBase(BaseModel):
    patient_id: int
    custom_name: Optional[str] = None
    date: str
    patient_name: Optional[str] = None
    date_of_birth: Optional[str] = None
    gender: Optional[str] = None
    contact_info: Optional[str] = None
    chief_complaint: Optional[str] = None
    present_illness: Optional[str] = None
    past_medical_history: Optional[str] = None
    medications: Optional[str] = None
    allergies: Optional[str] = None
    family_history: Optional[str] = None
    social_history: Optional[str] = None
    vital_signs: Optional[str] = None
    physical_exam: Optional[str] = None
    assessment: Optional[str] = None
    plan: Optional[str] = None
    follow_up: Optional[str] = None


class NewPatientFormResponse(NewPatientFormBase):
    id: int
    created_at: str
    updated_at: str

    class Config:
        from_attributes = True
