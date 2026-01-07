from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from .. import database, crud, schemas # Change from .. to app
router = APIRouter()

@router.post("/signup", response_model=schemas.UserResponse)
def signup(user: schemas.UserCreate, db: Session = Depends(database.get_db)):
    # Check if email exists
    db_user = crud.get_user_by_email(db, email=user.email)
    if db_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    # Save Name, DOB, and Blood Group
    return crud.create_user(db=db, user=user)

@router.post("/login")
def login(user_credentials: schemas.UserLogin, db: Session = Depends(database.get_db)):
    user = crud.get_user_by_email(db, email=user_credentials.email)
    if not user: 
        raise HTTPException(status_code=403, detail="Invalid Credentials")
    
    # Returns the Unique ID to the frontend
    return {"message": "Login Successful", "user_id": user.id, "name": user.full_name}