from fastapi import FastAPI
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
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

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