from fastapi import APIRouter, Depends, status, Body
from sqlalchemy.orm import Session
from JobTrackerApp.sql import schemas
from JobTrackerApp.services.user_service import UserService
from JobTrackerApp.database import SessionLocal

router = APIRouter()
user_service = UserService()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/signup", response_model=schemas.UserOut, status_code=status.HTTP_201_CREATED)
def signup(user: schemas.UserCreate, db: Session = Depends(get_db)):
    return user_service.signup(db, user)

@router.post("/login")
def login(user: schemas.UserLogin, db: Session = Depends(get_db)):
    return user_service.login(db, user)

@router.post("/logout")
def logout():
    # For JWT, logout is handled client-side by deleting the token
    return {"message": "Successfully logged out. Please delete your token on the client."}

@router.post("/refresh")
def refresh_token(refresh_token: str = Body(...)):
    return user_service.refresh_access_token_service(refresh_token)
