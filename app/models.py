from sqlalchemy import Column, Integer, String, Boolean, Text, ForeignKey, Date, DateTime, Float
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from .database import Base
from datetime import date

# 1. Family Table (Stores Group Information)
class Family(Base):
    __tablename__ = "families"
    id = Column(Integer, primary_key=True, index=True)
    family_name = Column(String(100), default="My Family")

# 2. User Table (Stores personal info & family links)
class User(Base):
    __tablename__ = "UserInfo"
    id = Column(Integer, primary_key=True, index=True)
    
    # Relationships
    diagnoses = relationship("Diagnosis", back_populates="owner")
    medical_records = relationship("MedicalHistory", back_populates="owner")
    
    # Core User Info
    full_name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, index=True)
    hashed_password = Column(String(255), nullable=False)
    dob = Column(Date, nullable=True)
    gender = Column(String(10), nullable=True)
    blood_group = Column(String(5), nullable=True)
    mobile_number = Column(String(20), nullable=True)
    address = Column(String(255), nullable=True)
    
    # Family Networking Columns
    family_id = Column(String(50), nullable=True)
    family_role = Column(String(50), nullable=True)
    is_main_member = Column(Boolean, default=False) 

    @property
    def age(self):
        if self.dob:
            today = date.today()
            return today.year - self.dob.year - ((today.month, today.day) < (self.dob.month, self.dob.day))
        return None

# 3. Diagnosis Table (Stores symptom check results)
class Diagnosis(Base):
    __tablename__ = "Diagnosis"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("UserInfo.id"))
    owner = relationship("User", back_populates="diagnoses")
    
    # Merged Detailed Fields
    symptoms = Column(Text, nullable=True)
    predicted_disease = Column(String(150), nullable=True)
    treatment_advice = Column(Text, nullable=True)
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    visibility = Column(String(10), default="public")

# 4. HealthTips Table
class HealthTip(Base):
    __tablename__ = "HealthTips"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    content = Column(Text, nullable=False)

# 5. Medical History Table (For Manual Record Keeping)
class MedicalHistory(Base):
    __tablename__ = "MedicalRecords"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("UserInfo.id"), nullable=False)
    owner = relationship("User", back_populates="medical_records")
    illness = Column(String(150), nullable=False)
    doctor_name = Column(String(100), nullable=True)
    hospital_name = Column(String(150), nullable=True)
    appointment_date = Column(Date, nullable=True)

# 6. Invitations Table (Handles Family Group Requests)
class FamilyConnection(Base):
    __tablename__ = "family_connections"
    id = Column(Integer, primary_key=True, index=True)
    sender_id = Column(Integer, ForeignKey("UserInfo.id"))
    receiver_id = Column(Integer, ForeignKey("UserInfo.id"))
    receiver_role = Column(String(50))   
    target_family_id = Column(String(50)) 
    status = Column(String(20), default="pending") 
    created_at = Column(DateTime(timezone=True), server_default=func.now())