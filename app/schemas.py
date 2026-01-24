from pydantic import BaseModel, EmailStr
from typing import List,Optional
<<<<<<< HEAD
from datetime import datetime,date
=======
from datetime import datetime
>>>>>>> 8946133d07972677649c3520545f1574f01be0cd

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    user_id:Optional[int]=None

class UserBase(BaseModel):
    email:EmailStr
    full_name:str
<<<<<<< HEAD
  
    blood_group:Optional[str]=None
    dob:Optional[date]=None
=======
>>>>>>> 8946133d07972677649c3520545f1574f01be0cd

class UserCreate(UserBase):
    password: str

class UserLogin(BaseModel):
    email:str
    password:str

class UserResponse(UserBase):
    id:int
<<<<<<< HEAD
    mobile_number:Optional[str]=None
    address:Optional[str]=None
    blood_group:Optional[str]=None
    dob:Optional[date]=None
    gender:Optional[str]=None
=======
>>>>>>> 8946133d07972677649c3520545f1574f01be0cd

    class Config:
        from_attributes=True

<<<<<<< HEAD
class UserUpdate(BaseModel):
    full_name:Optional[str]=None
    mobile_number:Optional[str]=None
    address:Optional[str]=None
    blood_group:Optional[str]=None
    dob:Optional[date]=None
    gender:Optional[str]=None

class UserPasswordChange(BaseModel):
    old_password:str
    new_password:str

class SymptomInput(BaseModel):
    symptoms:List[str]
=======
class SymptomInput(BaseModel):
    symptoms:List[str]
    days_sick:int
    pain_level:int
>>>>>>> 8946133d07972677649c3520545f1574f01be0cd
    age:int
    gender:str

class Diagnosis(BaseModel):
    id:int
    predicted_disease:str
    suggested_treatment:str
    created_at:datetime
    symptoms:str
<<<<<<< HEAD
    urgency: str
    full_response: str
=======
>>>>>>> 8946133d07972677649c3520545f1574f01be0cd

    class Config:
        from_attributes=True

class CreateMedicalRecord(BaseModel):
    illness:str
    doctor_name:Optional[str]
    hospital_name:Optional[str]
    appointment_date:Optional[str]

class MedicalRecordResponse(CreateMedicalRecord):
    id:int
    user_id:int

    class Config:
        from_attributes=True