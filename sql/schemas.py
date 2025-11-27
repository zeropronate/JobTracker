# Pydantic schemas for Job Tracker
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
from enum import Enum

class JobStatus(str, Enum):
    applied = "applied"
    interviewing = "interviewing"
    offered = "offered"

class JobBase(BaseModel):
    title: str
    company: str
    status: JobStatus
    applied_date: datetime
    notes: Optional[str] = None

class JobCreate(JobBase):
    pass

class JobUpdate(BaseModel):
    title: Optional[str]
    company: Optional[str]
    status: Optional[JobStatus]
    applied_date: Optional[datetime]
    notes: Optional[str]

class JobOut(JobBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True

class UserCreate(BaseModel):
    username: str
    email: str
    password: str

class UserLogin(BaseModel):
    username: str
    password: str

class UserOut(BaseModel):
    id: int
    username: str
    email: str
    created_at: datetime

    class Config:
        orm_mode = True
