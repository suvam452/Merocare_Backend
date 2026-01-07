from fastapi import FastAPI

from .import schemas

from . import crud, database, models
from .database import engine
from . import models
app = FastAPI()

@app.get("/")
def read_root():
    return {"Status": "Dtabase connected and server running"}

from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from .import schemas

# Create tables
models.Base.metadata.create_all(bind=database.engine)

app = FastAPI()

@app.post("/signup", response_model=schemas.UserResponse)
def create_user(user: schemas.UserCreate, db: Session = Depends(database.get_db)):
    # Check if email already exists
    db_user = db.query(models.User).filter(models.User.email == user.email).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    return crud.create_user(db=db, user=user)

from fastapi import FastAPI
from .database import engine
from app.router import authentication
from .import models # Change from . to app
from fastapi.middleware.cors import CORSMiddleware
# Create the users table in MySQL
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="MeroCare")

# CORS allows your React Native app to talk to the backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(authentication.router, tags=["Authentication"])

@app.get("/")
def read_root():
    return {"message": "MeroCare Backend User is Running"}