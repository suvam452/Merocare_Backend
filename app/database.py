from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# REPLACE 'root' and 'password' with your actual MySQL credentials
# Format: mysql+pymysql://username:password@localhost:3306/db_name
SQLALCHEMY_DATABASE_URL = "mysql+pymysql://root:root@localhost/health_db"

# Create the connection engine
engine = create_engine(SQLALCHEMY_DATABASE_URL)

# Create a SessionLocal class. Each instance is a database session.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for your models later
Base = declarative_base()

# Dependency (The Helper function to open/close connections)
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()