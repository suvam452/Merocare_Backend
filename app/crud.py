from sqlalchemy.orm import Session
from .import models,schemas,utils

def get_user_by_email(db:Session,email:str):
    return db.query(models.User).filter(models.User.email==email).first()

def create_user(db:Session,user:schemas.UserCreate):
    hashed_password=utils.Hash.bcrypt(user.password)
    db_user=models.User(
        email=user.email,
        full_name=user.full_name,
<<<<<<< HEAD
        hashed_password=hashed_password,
        dob=user.dob,
        blood_group=user.blood_group,
     
=======
        hashed_password=hashed_password
>>>>>>> 8946133d07972677649c3520545f1574f01be0cd
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user