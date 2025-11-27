# FastAPI app for Job Tracker
from fastapi import FastAPI
from JobTrackerApp.routes.job_routes import router as job_router
from JobTrackerApp.routes.auth_routes import router as auth_router

app = FastAPI()

app.include_router(job_router)
app.include_router(auth_router)
