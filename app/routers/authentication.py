from fastapi import APIRouter,Depends,HTTPException,status
from sqlalchemy.orm import Session
<<<<<<< HEAD
from .. import database,schemas,models,utils,crud,oauth2
from fastapi.security import OAuth2PasswordRequestForm
=======
from .. import database,schemas,models,utils,crud
>>>>>>> 8946133d07972677649c3520545f1574f01be0cd

router=APIRouter()

@router.post("/signup",response_model=schemas.UserResponse)
def create_user(user:schemas.UserCreate,db:Session=Depends(database.get_db)):
    db_user=crud.get_user_by_email(db,email=user.email)
    if db_user:
        raise HTTPException(status_code=400,detail="Email already registered")
<<<<<<< HEAD
    new_user=crud.create_user(db=db,user=user)
    print(f"Debug:Saved User to db with id : {new_user.id}")
    return new_user

@router.post("/login",response_model=schemas.Token)
def login(user_credentials:OAuth2PasswordRequestForm=Depends(),db:Session=Depends(database.get_db)):
    user=crud.get_user_by_email(db,email=user_credentials.username)
    if not user or not utils.Hash.verify(user_credentials.password,user.hashed_password):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="Invalid Credentials")
    access_token=oauth2.create_access_token(data={"user_id":str(user.id)})
    return {"access_token":access_token,"token_type":"bearer"}
=======
    return crud.create_user(db=db,user=user)

@router.post("/login")
def login(user_credentials:schemas.UserLogin,db:Session=Depends(database.get_db)):
    user=crud.get_user_by_email(db,email=user_credentials.email)
    if not user or not utils.Hash.verify(user_credentials.password,user.hashed_password):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="Invalid Credentials")
    return {"message":"Login Successful","user_id":user.id}
>>>>>>> 8946133d07972677649c3520545f1574f01be0cd
