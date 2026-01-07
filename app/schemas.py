from pydantic import BaseModel, EmailStr
from datetime import date
from .enums import BloodGroup

# What the React Native app sends for Signup
class UserCreate(BaseModel):
    email: EmailStr
    password: str
    full_name: str
    dob: date
    blood_group: BloodGroup

# What the React Native app sends for Login
class UserLogin(BaseModel):
    email: EmailStr
    password: str

# What the backend sends back to the app
class UserResponse(BaseModel):
    id: int
    email: EmailStr
    full_name: str
    dob: date
    blood_group: str

    class Config:
        from_attributes = True