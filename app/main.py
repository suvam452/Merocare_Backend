from fastapi import FastAPI
<<<<<<< HEAD
from fastapi.middleware.cors import CORSMiddleware
from . import models
from .database import engine
from .routers import authentication, users, diagnosis

# 1. Create tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="MeroCare")

# 2. Add CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
=======
from .database import engine, Base
from fastapi.middleware.cors import CORSMiddleware
from .routers import authentication,users,diagnosis
from . import models

Base.metadata.create_all(bind=engine)
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="MeroCare",
              version="1.0.0")

#CORS Configuration
origins=["http://localhost",
          "http://localhost:8000",
          "http://10.0.2.2:8000",
          "*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
>>>>>>> 8946133d07972677649c3520545f1574f01be0cd
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

<<<<<<< HEAD
# 3. Include Routers with Prefixes
#  We put tags here for Authentication and Diagnosis
app.include_router(authentication.router, tags=["Authentication"])
app.include_router(diagnosis.router, prefix="/diagnosis", tags=["Diagnosis"])

# Important: We add prefix="/users" but NO tags here, 
# because we will define specific tags inside the users.py file.
app.include_router(users.router, prefix="/users")

@app.get("/", tags=["Root"])
def read_root():
    return {"message": "MeroCare Backend Connected Successfully"}
=======
app.include_router(authentication.router,tags=["Authentication"])
app.include_router(users.router,prefix="/users",tags=["Users"])
app.include_router(diagnosis.router,prefix="/diagnosis",tags=["Diagnosis"])



@app.get("/")
def read_root():
    return {"Connected Successfully"}
>>>>>>> 8946133d07972677649c3520545f1574f01be0cd
