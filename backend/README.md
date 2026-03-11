# Backend - Speech-to-Text Medical System API

FastAPI application for managing patients and medical documents with speech-to-text transcription.

## Requirements

- Python 3.10+
- Deepgram API key (for audio transcription)
- HuggingFace API token (for data extraction)

## Setup

1. Create and activate a virtual environment:

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/macOS
source venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Create a `.env` file in the `backend/` directory (see `.env.example` for reference):

```
DEEPGRAM_API_KEY=your_key
HF_TOKEN=your_token
OPENAI_API_KEY=your_key
```

4. Run the server:

```bash
uvicorn app.main:app --reload
```

The API will be available at http://localhost:8000 and the docs at http://localhost:8000/docs.

The SQLite database (`medical_records.db`) is created automatically on first startup.

## Project Structure

```
backend/
  app/
    main.py                  Application factory, CORS, controller registration
    config.py                Loads API keys from .env and settings from config.yaml
    database.py              SQLite + SQLAlchemy engine, session, init
    entities/                SQLAlchemy ORM models (one file per table)
      base.py                DeclarativeBase
      doctor.py              Doctor entity
      patient.py             Patient entity
      document.py            MedicalDocument entity
      medical_report.py      MedicalReport entity
      consultation_form.py   ConsultationForm entity
      prescription_form.py   PrescriptionForm entity
      echocardiography_form.py  EchocardiographyForm entity
      new_patient_form.py    NewPatientForm entity
    schemas/                 Pydantic request/response models (one file per domain)
      doctor.py              DoctorCreate, DoctorLogin, DoctorResponse, LoginResponse
      patient.py             PatientCreate, PatientUpdate, PatientResponse
      document.py            MedicalDocumentCreate, MedicalDocumentUpdate, MedicalDocumentResponse
      recording.py           ProcessRecordingResponse
      medical_report.py      MedicalReportBase, MedicalReportResponse
      consultation_form.py   ConsultationFormBase, ConsultationFormResponse
      prescription_form.py   PrescriptionFormBase, PrescriptionFormResponse
      echocardiography_form.py  EchocardiographyFormBase, EchocardiographyFormResponse
      new_patient_form.py    NewPatientFormBase, NewPatientFormResponse
    controllers/             API route handlers (one file per resource)
      auth.py                Doctor registration, login, logout, sessions
      patients.py            Patient CRUD operations
      documents.py           Generic medical document CRUD
      medical_reports.py     Medical report CRUD
      consultation_forms.py  Consultation form CRUD
      prescription_forms.py  Prescription form CRUD
      echocardiography_forms.py  Echocardiography form CRUD
      new_patient_forms.py   New patient intake form CRUD
      recording.py           Audio upload, transcription, data extraction
    services/                Business logic
      transcription_service.py   Deepgram audio transcription
      extraction_service.py      HuggingFace LLM data extraction
      text_processing.py         Romanian text/measurement parsing
    utils/                   Helpers
      encoding.py            Safe string encoding helpers
  config.yaml                Non-sensitive configuration (CORS, LLM, schemas)
  requirements.txt
  .env                       (not in git)
  .env.example
```

## API Endpoints

All endpoints are documented at `/docs` (Swagger UI) when the server is running.

Main route groups:

- `/api/auth` -- authentication (register, login, logout)
- `/api/patients` -- patient management
- `/api/documents` -- generic medical documents
- `/api/medical-reports` -- medical reports
- `/api/consultation-forms` -- consultation forms
- `/api/prescription-forms` -- prescription forms
- `/api/echocardiography-forms` -- echocardiography forms
- `/api/new-patient-forms` -- new patient intake forms
- `/api/process-recording` -- audio transcription and data extraction
