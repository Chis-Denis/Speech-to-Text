import json
from datetime import datetime
from typing import List

from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session

from app.schemas.document import MedicalDocumentCreate, MedicalDocumentUpdate, MedicalDocumentResponse
from app.database import get_db
from app.entities.document import MedicalDocument
from app.entities.patient import Patient

router = APIRouter()


def _row_to_dict(doc: MedicalDocument) -> dict:
    result = {
        "id": doc.id,
        "patient_id": doc.patient_id,
        "patient_name": doc.patient_name,
        "document_type": doc.document_type,
        "document_id": doc.document_id,
        "custom_name": doc.custom_name,
        "date": doc.date,
        "created_at": doc.created_at,
        "updated_at": doc.updated_at,
    }
    try:
        result["data"] = json.loads(doc.data) if isinstance(doc.data, str) else {}
    except (json.JSONDecodeError, TypeError):
        result["data"] = {}
    return result


@router.get("/", response_model=List[MedicalDocumentResponse])
async def get_documents(db: Session = Depends(get_db)):
    docs = db.query(MedicalDocument).order_by(MedicalDocument.created_at.desc()).all()
    return [_row_to_dict(d) for d in docs]


@router.get("/patient/{patient_id}", response_model=List[MedicalDocumentResponse])
async def get_documents_by_patient(patient_id: int, db: Session = Depends(get_db)):
    docs = (
        db.query(MedicalDocument)
        .filter(MedicalDocument.patient_id == patient_id)
        .order_by(MedicalDocument.created_at.desc())
        .all()
    )
    return [_row_to_dict(d) for d in docs]


@router.get("/{document_id}", response_model=MedicalDocumentResponse)
async def get_document(document_id: int, db: Session = Depends(get_db)):
    doc = db.query(MedicalDocument).filter(MedicalDocument.id == document_id).first()
    if not doc:
        raise HTTPException(status_code=404, detail="Document not found")
    return _row_to_dict(doc)


@router.post("/", response_model=MedicalDocumentResponse)
async def create_document(document: MedicalDocumentCreate, db: Session = Depends(get_db)):
    patient = db.query(Patient).filter(Patient.id == document.patient_id).first()
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")

    current_time = datetime.now().isoformat()
    doc_dict = document.model_dump()
    data_json = json.dumps(doc_dict.pop("data")) if isinstance(doc_dict.get("data"), dict) else doc_dict.pop("data", "{}")

    new_doc = MedicalDocument(**doc_dict, data=data_json, created_at=current_time, updated_at=current_time)
    db.add(new_doc)
    db.commit()
    db.refresh(new_doc)
    return _row_to_dict(new_doc)


@router.put("/{document_id}", response_model=MedicalDocumentResponse)
async def update_document(document_id: int, document: MedicalDocumentUpdate, db: Session = Depends(get_db)):
    db_doc = db.query(MedicalDocument).filter(MedicalDocument.id == document_id).first()
    if not db_doc:
        raise HTTPException(status_code=404, detail="Document not found")

    update_data = document.model_dump()
    data_value = update_data.pop("data", {})
    data_json = json.dumps(data_value) if isinstance(data_value, dict) else data_value

    for key, value in update_data.items():
        setattr(db_doc, key, value)
    db_doc.data = data_json
    db_doc.updated_at = datetime.now().isoformat()

    db.commit()
    db.refresh(db_doc)
    return _row_to_dict(db_doc)


@router.delete("/{document_id}")
async def delete_document(document_id: int, db: Session = Depends(get_db)):
    db_doc = db.query(MedicalDocument).filter(MedicalDocument.id == document_id).first()
    if not db_doc:
        raise HTTPException(status_code=404, detail="Document not found")

    db.delete(db_doc)
    db.commit()
    return {"message": "Document deleted successfully"}
