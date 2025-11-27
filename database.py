# Database connection for Job Tracker
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from JobTrackerApp.sql.models import Base
import os

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:postgres@localhost/jobtracker")

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Create tables
Base.metadata.create_all(bind=engine)
