import uuid
from datetime import datetime, timedelta

from fastapi import APIRouter, HTTPException, Depends, Request
from passlib.context import CryptContext
from sqlalchemy.orm import Session

from app.schemas.doctor import DoctorCreate, DoctorLogin, DoctorResponse, LoginResponse
from app.database import get_db
from app.entities.doctor import Doctor
from app.config import SESSION_TIMEOUT_HOURS, MIN_PASSWORD_LENGTH, HASH_SCHEME

router = APIRouter()
pwd_context = CryptContext(schemes=[HASH_SCHEME], deprecated="auto")
active_sessions = {}


def hash_password(password: str) -> str:
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)


def cleanup_expired_sessions():
    now = datetime.now()
    expired = [
        token for token, data in active_sessions.items()
        if (isinstance(data, dict) and (now - data.get("created_at", now)) > timedelta(hours=SESSION_TIMEOUT_HOURS))
        or isinstance(data, int)
    ]
    for token in expired:
        del active_sessions[token]


def get_current_doctor_id(request: Request) -> int:
    cleanup_expired_sessions()

    authorization = request.headers.get("Authorization") or request.headers.get("authorization")
    if not authorization:
        raise HTTPException(status_code=401, detail="Not authenticated")

    token = authorization.replace("Bearer ", "").strip() if authorization.startswith("Bearer ") else authorization.strip()

    if token not in active_sessions:
        raise HTTPException(status_code=401, detail="Session expired or invalid")

    session_data = active_sessions[token]

    if isinstance(session_data, dict):
        created_at = session_data.get("created_at")
        if created_at and (datetime.now() - created_at) > timedelta(hours=SESSION_TIMEOUT_HOURS):
            del active_sessions[token]
            raise HTTPException(status_code=401, detail="Session expired or invalid")
        return session_data.get("doctor_id")

    return session_data


@router.post("/register", response_model=LoginResponse)
async def register_doctor(doctor: DoctorCreate, db: Session = Depends(get_db)):
    if doctor.password != doctor.confirm_password:
        raise HTTPException(status_code=400, detail="Passwords do not match")

    if len(doctor.password) < MIN_PASSWORD_LENGTH:
        raise HTTPException(status_code=400, detail=f"Password must be at least {MIN_PASSWORD_LENGTH} characters")

    existing = db.query(Doctor).filter(Doctor.username == doctor.username).first()
    if existing:
        raise HTTPException(status_code=400, detail="Username already exists")

    current_time = datetime.now().isoformat()
    new_doctor = Doctor(
        username=doctor.username,
        password_hash=hash_password(doctor.password),
        created_at=current_time,
        updated_at=current_time,
    )
    db.add(new_doctor)
    db.commit()
    db.refresh(new_doctor)

    return LoginResponse(
        success=True,
        doctor_id=new_doctor.id,
        username=new_doctor.username,
        message="Account created successfully",
    )


@router.post("/login", response_model=LoginResponse)
async def login_doctor(doctor: DoctorLogin, db: Session = Depends(get_db)):
    db_doctor = db.query(Doctor).filter(Doctor.username == doctor.username).first()

    if not db_doctor:
        raise HTTPException(status_code=401, detail="Invalid username or password")

    if not verify_password(doctor.password, db_doctor.password_hash):
        raise HTTPException(status_code=401, detail="Invalid username or password")

    session_token = str(uuid.uuid4())
    active_sessions[session_token] = {"doctor_id": db_doctor.id, "created_at": datetime.now()}

    return LoginResponse(
        success=True,
        doctor_id=db_doctor.id,
        username=db_doctor.username,
        message="Login successful",
        token=f"Bearer {session_token}",
    )


@router.post("/logout")
async def logout_doctor(request: Request):
    authorization = request.headers.get("Authorization") or request.headers.get("authorization")
    if not authorization:
        return {"success": True, "message": "Already logged out"}

    try:
        token = authorization.replace("Bearer ", "").strip() if authorization.startswith("Bearer ") else authorization.strip()
        if token in active_sessions:
            del active_sessions[token]
    except Exception:
        pass

    return {"success": True, "message": "Logged out successfully"}


@router.get("/me", response_model=DoctorResponse)
async def get_current_doctor(doctor_id: int = Depends(get_current_doctor_id), db: Session = Depends(get_db)):
    db_doctor = db.query(Doctor).filter(Doctor.id == doctor_id).first()

    if not db_doctor:
        raise HTTPException(status_code=404, detail="Doctor not found")

    return DoctorResponse(
        id=db_doctor.id,
        username=db_doctor.username,
        created_at=db_doctor.created_at,
    )
