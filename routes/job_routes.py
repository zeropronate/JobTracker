from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordBearer
from JobTrackerApp.sql import schemas
from JobTrackerApp.services.job_service import JobService
from JobTrackerApp.services.user_service import UserService
from JobTrackerApp.database import SessionLocal
from typing import List

job_service = JobService()
user_service = UserService()

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/login")

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    username = user_service.decode_access_token(token)
    if not username:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid or expired token")
    user = job_service.get_user_by_username(db, username)
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="User not found")
    return user

@router.post("/jobs", response_model=schemas.JobOut, status_code=status.HTTP_201_CREATED)
def create_job(job: schemas.JobCreate, db: Session = Depends(get_db), current_user: schemas.UserOut = Depends(get_current_user)):
    return job_service.create_job(db, job)

@router.get("/jobs", response_model=List[schemas.JobOut])
def get_jobs(db: Session = Depends(get_db), current_user: schemas.UserOut = Depends(get_current_user)):
    return job_service.get_jobs(db)

@router.get("/jobs/{job_id}", response_model=schemas.JobOut)
def get_job(job_id: int, db: Session = Depends(get_db), current_user: schemas.UserOut = Depends(get_current_user)):
    job = job_service.get_job_by_id(db, job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    return job

@router.put("/jobs/{job_id}", response_model=schemas.JobOut)
def update_job(job_id: int, job_data: schemas.JobUpdate, db: Session = Depends(get_db), current_user: schemas.UserOut = Depends(get_current_user)):
    job = job_service.update_job(db, job_id, job_data)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    return job

@router.delete("/jobs/{job_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_job(job_id: int, db: Session = Depends(get_db), current_user: schemas.UserOut = Depends(get_current_user)):
    job = job_service.delete_job(db, job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    return None

