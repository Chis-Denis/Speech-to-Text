from datetime import datetime
from typing import List

from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session

from app.schemas.consultation_form import ConsultationFormBase, ConsultationFormResponse
from app.database import get_db
from app.entities.consultation_form import ConsultationForm
from app.entities.patient import Patient

router = APIRouter()


@router.get("/patient/{patient_id}", response_model=List[ConsultationFormResponse])
async def get_consultation_forms(patient_id: int, db: Session = Depends(get_db)):
    forms = (
        db.query(ConsultationForm)
        .filter(ConsultationForm.patient_id == patient_id)
        .order_by(ConsultationForm.created_at.desc())
        .all()
    )
    return forms


@router.get("/{form_id}", response_model=ConsultationFormResponse)
async def get_consultation_form(form_id: int, db: Session = Depends(get_db)):
    form = db.query(ConsultationForm).filter(ConsultationForm.id == form_id).first()
    if not form:
        raise HTTPException(status_code=404, detail="Form not found")
    return form


@router.post("/", response_model=ConsultationFormResponse)
async def create_consultation_form(form_data: ConsultationFormBase, db: Session = Depends(get_db)):
    if not db.query(Patient).filter(Patient.id == form_data.patient_id).first():
        raise HTTPException(status_code=404, detail="Patient not found")

    current_time = datetime.now().isoformat()
    new_form = ConsultationForm(**form_data.model_dump(), created_at=current_time, updated_at=current_time)
    db.add(new_form)
    db.commit()
    db.refresh(new_form)
    return new_form


@router.put("/{form_id}", response_model=ConsultationFormResponse)
async def update_consultation_form(form_id: int, form_data: ConsultationFormBase, db: Session = Depends(get_db)):
    form = db.query(ConsultationForm).filter(ConsultationForm.id == form_id).first()
    if not form:
        raise HTTPException(status_code=404, detail="Form not found")

    for key, value in form_data.model_dump().items():
        setattr(form, key, value)
    form.updated_at = datetime.now().isoformat()

    db.commit()
    db.refresh(form)
    return form


@router.delete("/{form_id}")
async def delete_consultation_form(form_id: int, db: Session = Depends(get_db)):
    form = db.query(ConsultationForm).filter(ConsultationForm.id == form_id).first()
    if not form:
        raise HTTPException(status_code=404, detail="Form not found")

    db.delete(form)
    db.commit()
    return {"message": "Form deleted successfully"}
