from fastapi import FastAPI, Depends, HTTPException, Security
from fastapi.security import APIKeyHeader
from pydantic import BaseModel
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker, Session

# -------------------------------
# DATABASE SETUP
# -------------------------------
DATABASE_URL = "sqlite:///./patients.db"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
Base = declarative_base()
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

class PatientDB(Base):
    __tablename__ = "patients"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    age = Column(Integer)

Base.metadata.create_all(bind=engine)

# -------------------------------
# Pydantic Schemas
# -------------------------------
class PatientCreate(BaseModel):
    name: str
    age: int

class PatientResponse(BaseModel):
    id: int
    name: str
    age: int

    class Config:
        orm_mode = True

# -------------------------------
# SECURITY LAYER (API KEY)
# -------------------------------
SECRET_API_KEY = "hive_mind_2026"  # production mein .env file mein rakho
api_key_header = APIKeyHeader(name="X-API-Key")

def verify_api_key(api_key: str = Security(api_key_header)):
    if api_key != SECRET_API_KEY:
        raise HTTPException(status_code=403, detail="Forbidden: Invalid API Key")
    return api_key

# -------------------------------
# FASTAPI APP INIT
# -------------------------------
app = FastAPI(title="The Honeybee Code Studio - Secured Patient API")

# -------------------------------
# DEPENDENCY: DATABASE SESSION
# -------------------------------
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# -------------------------------
# SECURED ENDPOINTS
# -------------------------------
@app.post("/patients/", response_model=PatientResponse)
def create_patient(patient: PatientCreate, db: Session = Depends(get_db), api_key: str = Depends(verify_api_key)):
    new_patient = PatientDB(name=patient.name, age=patient.age)
    db.add(new_patient)
    db.commit()
    db.refresh(new_patient)
    print(f"Mock Twilio Alert: SMS Sent for {new_patient.name}!")
    return new_patient

@app.get("/patients/", response_model=list[PatientResponse])
def get_all_patients(db: Session = Depends(get_db), api_key: str = Depends(verify_api_key)):
    patients = db.query(PatientDB).all()
    return patients