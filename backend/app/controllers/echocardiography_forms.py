from datetime import datetime
from typing import List

from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session

from app.schemas.echocardiography_form import EchocardiographyFormBase, EchocardiographyFormResponse
from app.database import get_db
from app.entities.echocardiography_form import EchocardiographyForm
from app.entities.patient import Patient

router = APIRouter()


@router.get("/patient/{patient_id}", response_model=List[EchocardiographyFormResponse])
async def get_echocardiography_forms(patient_id: int, db: Session = Depends(get_db)):
    forms = (
        db.query(EchocardiographyForm)
        .filter(EchocardiographyForm.patient_id == patient_id)
        .order_by(EchocardiographyForm.created_at.desc())
        .all()
    )
    return forms


@router.get("/{form_id}", response_model=EchocardiographyFormResponse)
async def get_echocardiography_form(form_id: int, db: Session = Depends(get_db)):
    form = db.query(EchocardiographyForm).filter(EchocardiographyForm.id == form_id).first()
    if not form:
        raise HTTPException(status_code=404, detail="Form not found")
    return form


@router.post("/", response_model=EchocardiographyFormResponse)
async def create_echocardiography_form(form_data: EchocardiographyFormBase, db: Session = Depends(get_db)):
    if not db.query(Patient).filter(Patient.id == form_data.patient_id).first():
        raise HTTPException(status_code=404, detail="Patient not found")

    current_time = datetime.now().isoformat()
    form_dict = form_data.model_dump(by_alias=False)
    new_form = EchocardiographyForm(**form_dict, created_at=current_time, updated_at=current_time)
    db.add(new_form)
    db.commit()
    db.refresh(new_form)
    return new_form


@router.put("/{form_id}", response_model=EchocardiographyFormResponse)
async def update_echocardiography_form(form_id: int, form_data: EchocardiographyFormBase, db: Session = Depends(get_db)):
    form = db.query(EchocardiographyForm).filter(EchocardiographyForm.id == form_id).first()
    if not form:
        raise HTTPException(status_code=404, detail="Form not found")

    for key, value in form_data.model_dump(by_alias=False).items():
        setattr(form, key, value)
    form.updated_at = datetime.now().isoformat()

    db.commit()
    db.refresh(form)
    return form


@router.delete("/{form_id}")
async def delete_echocardiography_form(form_id: int, db: Session = Depends(get_db)):
    form = db.query(EchocardiographyForm).filter(EchocardiographyForm.id == form_id).first()
    if not form:
        raise HTTPException(status_code=404, detail="Form not found")

    db.delete(form)
    db.commit()
    return {"message": "Form deleted successfully"}
