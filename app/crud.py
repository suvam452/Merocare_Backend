from sqlalchemy.orm import Session
from . import models, schemas, utils# Change from . to app

def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(models.User.email == email).first()

def create_user(db: Session, user: schemas.UserCreate):
    # Hash the password using your friend's utility
    hashed_pwd = utils.Hash.bcrypt(user.password)
    
    # Save EVERYTHING including your parts
    db_user = models.User(
        email=user.email,
        hashed_password=hashed_pwd,
        full_name=user.full_name,
        dob=user.dob,
        blood_group=user.blood_group.value,
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user