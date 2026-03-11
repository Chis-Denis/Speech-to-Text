from typing import Optional

from pydantic import BaseModel, Field


class EchocardiographyFormBase(BaseModel):
    patient_id: int
    custom_name: Optional[str] = None
    date: str
    aorta_la_inel: Optional[str] = None
    aorta_la_sinusur_levart_sagva: Optional[str] = None
    aorta_ascendenta: Optional[str] = None
    as_value: Optional[str] = Field(None, alias="as")
    ventricul_drept: Optional[str] = None
    atriu_stang: Optional[str] = None
    vd: Optional[str] = None

    class Config:
        populate_by_name = True


class EchocardiographyFormResponse(EchocardiographyFormBase):
    id: int
    created_at: str
    updated_at: str

    class Config:
        from_attributes = True
        populate_by_name = True
