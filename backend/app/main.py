from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import CORS_ORIGINS, APP_TITLE, APP_VERSION
from app.database import init_db
from app.controllers import (
    auth,
    patients,
    documents,
    new_patient_forms,
    medical_reports,
    consultation_forms,
    prescription_forms,
    echocardiography_forms,
    recording,
)

init_db()

app = FastAPI(
    title=APP_TITLE,
    version=APP_VERSION,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix="/api/auth", tags=["authentication"])
app.include_router(patients.router, prefix="/api/patients", tags=["patients"])
app.include_router(new_patient_forms.router, prefix="/api/new-patient-forms", tags=["new-patient-forms"])
app.include_router(medical_reports.router, prefix="/api/medical-reports", tags=["medical-reports"])
app.include_router(consultation_forms.router, prefix="/api/consultation-forms", tags=["consultation-forms"])
app.include_router(prescription_forms.router, prefix="/api/prescription-forms", tags=["prescription-forms"])
app.include_router(echocardiography_forms.router, prefix="/api/echocardiography-forms", tags=["echocardiography-forms"])
app.include_router(documents.router, prefix="/api/documents", tags=["documents"])
app.include_router(recording.router, prefix="/api", tags=["transcription"])


@app.get("/")
def read_root():
    return {"message": APP_TITLE, "version": APP_VERSION, "docs": "/docs"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}
