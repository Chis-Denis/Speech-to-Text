from datetime import datetime
from typing import List

from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session

from app.schemas.patient import PatientCreate, PatientUpdate, PatientResponse
from app.database import get_db
from app.entities import Patient, MedicalReport, ConsultationForm, PrescriptionForm, EchocardiographyForm, NewPatientForm
from app.controllers.auth import get_current_doctor_id

router = APIRouter()


@router.get("/", response_model=List[PatientResponse])
async def get_patients(doctor_id: int = Depends(get_current_doctor_id), db: Session = Depends(get_db)):
    patients = (
        db.query(Patient)
        .filter(Patient.doctor_id == doctor_id)
        .order_by(Patient.created_at.desc())
        .all()
    )
    return patients


@router.get("/{patient_id}", response_model=PatientResponse)
async def get_patient(patient_id: int, doctor_id: int = Depends(get_current_doctor_id), db: Session = Depends(get_db)):
    patient = db.query(Patient).filter(Patient.id == patient_id, Patient.doctor_id == doctor_id).first()
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")
    return patient


@router.post("/", response_model=PatientResponse)
async def create_patient(patient: PatientCreate, doctor_id: int = Depends(get_current_doctor_id), db: Session = Depends(get_db)):
    current_time = datetime.now().isoformat()
    new_patient = Patient(
        doctor_id=doctor_id,
        **patient.model_dump(),
        created_at=current_time,
        updated_at=current_time,
    )
    db.add(new_patient)
    db.commit()
    db.refresh(new_patient)
    return new_patient


@router.put("/{patient_id}", response_model=PatientResponse)
async def update_patient(patient_id: int, patient: PatientUpdate, doctor_id: int = Depends(get_current_doctor_id), db: Session = Depends(get_db)):
    db_patient = db.query(Patient).filter(Patient.id == patient_id, Patient.doctor_id == doctor_id).first()
    if not db_patient:
        raise HTTPException(status_code=404, detail="Patient not found")

    for key, value in patient.model_dump().items():
        setattr(db_patient, key, value)
    db_patient.updated_at = datetime.now().isoformat()

    db.commit()
    db.refresh(db_patient)
    return db_patient


@router.delete("/{patient_id}")
async def delete_patient(patient_id: int, doctor_id: int = Depends(get_current_doctor_id), db: Session = Depends(get_db)):
    db_patient = db.query(Patient).filter(Patient.id == patient_id, Patient.doctor_id == doctor_id).first()
    if not db_patient:
        raise HTTPException(status_code=404, detail="Patient not found")

    deleted_counts = {
        "prescription_forms": db.query(PrescriptionForm).filter(PrescriptionForm.patient_id == patient_id).delete(),
        "consultation_forms": db.query(ConsultationForm).filter(ConsultationForm.patient_id == patient_id).delete(),
        "medical_reports": db.query(MedicalReport).filter(MedicalReport.patient_id == patient_id).delete(),
        "new_patient_forms": db.query(NewPatientForm).filter(NewPatientForm.patient_id == patient_id).delete(),
        "echocardiography_forms": db.query(EchocardiographyForm).filter(EchocardiographyForm.patient_id == patient_id).delete(),
    }

    db.delete(db_patient)
    db.commit()
    return {"message": "Patient and all associated documents deleted successfully", "deleted_documents": deleted_counts}
