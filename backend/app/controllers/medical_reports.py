from datetime import datetime
from typing import List

from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session

from app.schemas.medical_report import MedicalReportBase, MedicalReportResponse
from app.database import get_db
from app.entities.medical_report import MedicalReport
from app.entities.patient import Patient

router = APIRouter()


@router.get("/patient/{patient_id}", response_model=List[MedicalReportResponse])
async def get_medical_reports(patient_id: int, db: Session = Depends(get_db)):
    reports = (
        db.query(MedicalReport)
        .filter(MedicalReport.patient_id == patient_id)
        .order_by(MedicalReport.created_at.desc())
        .all()
    )
    return reports


@router.get("/{form_id}", response_model=MedicalReportResponse)
async def get_medical_report(form_id: int, db: Session = Depends(get_db)):
    report = db.query(MedicalReport).filter(MedicalReport.id == form_id).first()
    if not report:
        raise HTTPException(status_code=404, detail="Report not found")
    return report


@router.post("/", response_model=MedicalReportResponse)
async def create_medical_report(form_data: MedicalReportBase, db: Session = Depends(get_db)):
    if not db.query(Patient).filter(Patient.id == form_data.patient_id).first():
        raise HTTPException(status_code=404, detail="Patient not found")

    current_time = datetime.now().isoformat()
    new_report = MedicalReport(**form_data.model_dump(), created_at=current_time, updated_at=current_time)
    db.add(new_report)
    db.commit()
    db.refresh(new_report)
    return new_report


@router.put("/{form_id}", response_model=MedicalReportResponse)
async def update_medical_report(form_id: int, form_data: MedicalReportBase, db: Session = Depends(get_db)):
    report = db.query(MedicalReport).filter(MedicalReport.id == form_id).first()
    if not report:
        raise HTTPException(status_code=404, detail="Report not found")

    for key, value in form_data.model_dump().items():
        setattr(report, key, value)
    report.updated_at = datetime.now().isoformat()

    db.commit()
    db.refresh(report)
    return report


@router.delete("/{form_id}")
async def delete_medical_report(form_id: int, db: Session = Depends(get_db)):
    report = db.query(MedicalReport).filter(MedicalReport.id == form_id).first()
    if not report:
        raise HTTPException(status_code=404, detail="Report not found")

    db.delete(report)
    db.commit()
    return {"message": "Report deleted successfully"}
