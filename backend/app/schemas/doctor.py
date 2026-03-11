from pydantic import BaseModel


class DoctorBase(BaseModel):
    username: str


class DoctorCreate(DoctorBase):
    password: str
    confirm_password: str


class DoctorLogin(BaseModel):
    username: str
    password: str


class DoctorResponse(DoctorBase):
    id: int
    created_at: str

    class Config:
        from_attributes = True


class LoginResponse(BaseModel):
    success: bool
    doctor_id: int
    username: str
    message: str
    token: str | None = None
