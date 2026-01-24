from sqlalchemy.orm import Session
from . import models, schemas, utils

def get_user_by_email(db: Session, email: str):
    """Find a user by their email address"""
    return db.query(models.User).filter(models.User.email == email).first()

def create_user(db: Session, user: schemas.UserCreate):
    """Create a new user in the database with a hashed password"""
    hashed_password = utils.Hash.bcrypt(user.password)
    
    db_user = models.User(
        email=user.email,
        full_name=user.full_name,
        hashed_password=hashed_password,
        dob=user.dob,           # Keep this for Health Profile
        blood_group=user.blood_group # Keep this for Health Profile
    )
    
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user