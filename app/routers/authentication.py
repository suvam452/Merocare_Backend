from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from .. import database, schemas, models, utils, crud, oauth2
from fastapi.security import OAuth2PasswordRequestForm

router = APIRouter()

#  SIGNUP 
@router.post("/signup", response_model=schemas.UserResponse, tags=["Authentication"])
def create_user(user: schemas.UserCreate, db: Session = Depends(database.get_db)):
    db_user = crud.get_user_by_email(db, email=user.email)
    if db_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    new_user = crud.create_user(db=db, user=user)
    # Return the user object so the frontend knows signup was successful
    return new_user

@router.post("/login", response_model=schemas.Token, tags=["Authentication"])
def login(user_credentials: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(database.get_db)):
    # 1. Find user by email (OAuth2PasswordRequestForm uses 'username' field for email)
    user = crud.get_user_by_email(db, email=user_credentials.username)
    
    # 2. Verify password
    if not user or not utils.Hash.verify(user_credentials.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Invalid Credentials"
        )
    
    # 3. Create and return JWT Access Token
    access_token = oauth2.create_access_token(data={"user_id": str(user.id)})
    
    return {
        "access_token": access_token, 
        "token_type": "bearer",
        "user_id": user.id  # Optional: help frontend identify user immediately
    }