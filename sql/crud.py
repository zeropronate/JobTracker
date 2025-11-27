# CRUD functions for Job Tracker
from sqlalchemy.orm import Session
from . import models, schemas
from datetime import datetime
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# Create job

def create_job(db: Session, job: schemas.JobCreate):
    db_job = models.Job(
        title=job.title,
        company=job.company,
        status=job.status,
        applied_date=job.applied_date,
        notes=job.notes,
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow(),
    )
    db.add(db_job)
    db.commit()
    db.refresh(db_job)
    return db_job

# Get all jobs

def get_all_jobs(db: Session):
    return db.query(models.Job).order_by(models.Job.applied_date.desc()).all()

# Get job by ID

def get_job_by_id(db: Session, job_id: int):
    return db.query(models.Job).filter(models.Job.id == job_id).first()

# Update job

def update_job(db: Session, job_id: int, job_data: schemas.JobUpdate):
    db_job = get_job_by_id(db, job_id)
    if not db_job:
        return None
    for key, value in job_data.dict(exclude_unset=True).items():
        setattr(db_job, key, value)
    db_job.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(db_job)
    return db_job

# Delete job

def delete_job(db: Session, job_id: int):
    db_job = get_job_by_id(db, job_id)
    if not db_job:
        return None
    db.delete(db_job)
    db.commit()
    return db_job

# User CRUD functions

def get_user_by_username(db: Session, username: str):
    return db.query(models.User).filter(models.User.username == username).first()

def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(models.User.email == email).first()

def create_user(db: Session, user: schemas.UserCreate):
    hashed_password = pwd_context.hash(user.password)
    db_user = models.User(
        username=user.username,
        email=user.email,
        hashed_password=hashed_password,
        created_at=datetime.utcnow(),
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def verify_user(db: Session, username: str, password: str):
    user = get_user_by_username(db, username)
    if user and pwd_context.verify(password, user.hashed_password):
        return user
    return None
