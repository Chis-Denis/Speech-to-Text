from datetime import datetime
from typing import List

from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session

from app.schemas.new_patient_form import NewPatientFormBase, NewPatientFormResponse
from app.database import get_db
from app.entities.new_patient_form import NewPatientForm
from app.entities.patient import Patient

router = APIRouter()


@router.get("/patient/{patient_id}", response_model=List[NewPatientFormResponse])
async def get_new_patient_form(patient_id: int, db: Session = Depends(get_db)):
    forms = db.query(NewPatientForm).filter(NewPatientForm.patient_id == patient_id).all()
    return forms


@router.get("/{form_id}", response_model=NewPatientFormResponse)
async def get_new_patient_form_by_id(form_id: int, db: Session = Depends(get_db)):
    form = db.query(NewPatientForm).filter(NewPatientForm.id == form_id).first()
    if not form:
        raise HTTPException(status_code=404, detail="Form not found")
    return form


@router.post("/", response_model=NewPatientFormResponse)
async def create_new_patient_form(form_data: NewPatientFormBase, db: Session = Depends(get_db)):
    if not db.query(Patient).filter(Patient.id == form_data.patient_id).first():
        raise HTTPException(status_code=404, detail="Patient not found")

    existing = db.query(NewPatientForm).filter(NewPatientForm.patient_id == form_data.patient_id).first()
    current_time = datetime.now().isoformat()

    if existing:
        for key, value in form_data.model_dump().items():
            setattr(existing, key, value)
        existing.updated_at = current_time
        db.commit()
        db.refresh(existing)
        return existing

    new_form = NewPatientForm(**form_data.model_dump(), created_at=current_time, updated_at=current_time)
    db.add(new_form)
    db.commit()
    db.refresh(new_form)
    return new_form


@router.put("/{form_id}", response_model=NewPatientFormResponse)
async def update_new_patient_form(form_id: int, form_data: NewPatientFormBase, db: Session = Depends(get_db)):
    form = db.query(NewPatientForm).filter(NewPatientForm.id == form_id).first()
    if not form:
        raise HTTPException(status_code=404, detail="Form not found")

    if not db.query(Patient).filter(Patient.id == form_data.patient_id).first():
        raise HTTPException(status_code=404, detail="Patient not found")

    for key, value in form_data.model_dump().items():
        setattr(form, key, value)
    form.updated_at = datetime.now().isoformat()

    db.commit()
    db.refresh(form)
    return form


@router.delete("/{form_id}")
async def delete_new_patient_form_by_id(form_id: int, db: Session = Depends(get_db)):
    form = db.query(NewPatientForm).filter(NewPatientForm.id == form_id).first()
    if not form:
        raise HTTPException(status_code=404, detail="Form not found")

    db.delete(form)
    db.commit()
    return {"message": "Form deleted successfully"}


@router.delete("/patient/{patient_id}")
async def delete_new_patient_form(patient_id: int, db: Session = Depends(get_db)):
    deleted_count = db.query(NewPatientForm).filter(NewPatientForm.patient_id == patient_id).delete()
    db.commit()
    return {"message": "Form deleted successfully", "deleted_count": deleted_count}
