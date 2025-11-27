# Service layer for Job Tracker
from sqlalchemy.orm import Session
from JobTrackerApp.sql import schemas

class JobService:
    # Create job service
    def create_job(self, db: Session, job: schemas.JobCreate):
        from JobTrackerApp.sql.crud import create_job
        return create_job(db, job)

    # Get all jobs service
    def get_jobs(self, db: Session):
        from JobTrackerApp.sql.crud import get_all_jobs
        return get_all_jobs(db)

    # Get job by ID service
    def get_job_by_id(self, db: Session, job_id: int):
        from JobTrackerApp.sql.crud import get_job_by_id
        return get_job_by_id(db, job_id)

    # Update job service
    def update_job(self, db: Session, job_id: int, job_data: schemas.JobUpdate):
        from JobTrackerApp.sql.crud import update_job
        return update_job(db, job_id, job_data)

    # Delete job service
    def delete_job(self, db: Session, job_id: int):
        from JobTrackerApp.sql.crud import delete_job
        return delete_job(db, job_id)

    def get_user_by_username(self, db, username):
        from JobTrackerApp.sql.crud import get_user_by_username
        return get_user_by_username(db, username)
