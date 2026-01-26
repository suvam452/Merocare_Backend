from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from . import models
from .database import engine
from .routers import authentication, users, diagnosis

# 1. Create database tables on startup
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="MeroCare", version="1.0.0")

# 2. CORS Configuration
# We allow everything (*) so your React Native emulator can connect easily
origins = [
    "http://localhost",
    "http://localhost:8000",
    "http://10.0.2.2:8000",
    "*",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

# 3. Include Routers
# Authentication handles login/token logic
app.include_router(authentication.router, tags=["Authentication"])

# Diagnosis handles the symptom check logic
app.include_router(diagnosis.router, prefix="/diagnosis", tags=["Diagnosis"])

# Users handles family members, history, and profile logic
# (Prefix /users is applied here)
app.include_router(users.router, prefix="/users")

@app.get("/", tags=["Root"])
def read_root():
    return {"message": "MeroCare Backend Connected Successfully"}