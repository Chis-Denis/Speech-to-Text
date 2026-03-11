from app.schemas.doctor import DoctorBase, DoctorCreate, DoctorLogin, DoctorResponse, LoginResponse
from app.schemas.patient import PatientBase, PatientCreate, PatientUpdate, PatientResponse
from app.schemas.document import MedicalDocumentBase, MedicalDocumentCreate, MedicalDocumentUpdate, MedicalDocumentResponse
from app.schemas.recording import ProcessRecordingRequest, ProcessRecordingResponse
from app.schemas.medical_report import MedicalReportBase, MedicalReportResponse
from app.schemas.consultation_form import ConsultationFormBase, ConsultationFormResponse
from app.schemas.prescription_form import PrescriptionFormBase, PrescriptionFormResponse
from app.schemas.echocardiography_form import EchocardiographyFormBase, EchocardiographyFormResponse
from app.schemas.new_patient_form import NewPatientFormBase, NewPatientFormResponse
