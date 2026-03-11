from typing import Optional

from pydantic import BaseModel


class PrescriptionFormBase(BaseModel):
    patient_id: int
    custom_name: Optional[str] = None
    date: str
    medications: Optional[str] = None
    dosage: Optional[str] = None
    instructions: Optional[str] = None
    follow_up: Optional[str] = None


class PrescriptionFormResponse(PrescriptionFormBase):
    id: int
    created_at: str
    updated_at: str

    class Config:
        from_attributes = True
