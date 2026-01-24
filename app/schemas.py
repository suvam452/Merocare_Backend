from pydantic import BaseModel, EmailStr
from typing import List, Optional
from datetime import datetime, date

# AUTHENTICATION SCHEMAS 
class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    user_id: Optional[int] = None

# --- USER SCHEMAS 
class UserBase(BaseModel):
    email: EmailStr
    full_name: str
    blood_group: Optional[str] = None
    dob: Optional[date] = None

class UserCreate(UserBase):
    password: str

class UserLogin(BaseModel):
    email: str
    password: str

class UserResponse(UserBase):
    id: int
    mobile_number: Optional[str] = None
    address: Optional[str] = None
    gender: Optional[str] = None

    class Config:
        from_attributes = True

class UserUpdate(BaseModel):
    full_name: Optional[str] = None
    mobile_number: Optional[str] = None
    address: Optional[str] = None
    blood_group: Optional[str] = None
    dob: Optional[date] = None
    gender: Optional[str] = None

class UserPasswordChange(BaseModel):
    old_password: str
    new_password: str

# --- DIAGNOSIS SCHEMAS ---
class SymptomInput(BaseModel):
    symptoms: List[str]
    days_sick: Optional[int] = 0
    pain_level: Optional[int] = 0
    age: int
    gender: str

class Diagnosis(BaseModel):
    id: int
    predicted_disease: str
    suggested_treatment: Optional[str] = None
    created_at: datetime
    symptoms: str
    urgency: Optional[str] = "Normal"
    full_response: Optional[str] = None

    class Config:
        from_attributes = True

# MEDICAL RECORD SCHEMAS 
class CreateMedicalRecord(BaseModel):
    illness: str
    doctor_name: Optional[str] = None
    hospital_name: Optional[str] = None
    appointment_date: Optional[str] = None

class MedicalRecordResponse(CreateMedicalRecord):
    id: int
    user_id: int

    class Config:
        from_attributes = True