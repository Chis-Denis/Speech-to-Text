from typing import Optional

from pydantic import BaseModel


class MedicalReportBase(BaseModel):
    patient_id: int
    custom_name: Optional[str] = None
    date: str
    chief_complaint: Optional[str] = None
    history_of_present_illness: Optional[str] = None
    physical_examination: Optional[str] = None
    diagnosis: Optional[str] = None
    treatment: Optional[str] = None
    recommendations: Optional[str] = None


class MedicalReportResponse(MedicalReportBase):
    id: int
    created_at: str
    updated_at: str

    class Config:
        from_attributes = True
