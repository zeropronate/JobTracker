from sqlalchemy.orm import Session
from JobTrackerApp.sql import schemas
from JobTrackerApp.sql import crud
import jwt
from datetime import datetime, timedelta
from fastapi import HTTPException, status

class UserService:
    def __init__(self):
        self.SECRET_KEY = "your_secret_key_here"  # Replace with a secure key in production
        self.REFRESH_SECRET_KEY = "your_refresh_secret_key_here"  # Replace with a secure key in production
        self.ALGORITHM = "HS256"
        self.ACCESS_TOKEN_EXPIRE_MINUTES = 60
        self.REFRESH_TOKEN_EXPIRE_DAYS = 7

    # Signup service
    def signup(self, db: Session, user: schemas.UserCreate):
        if crud.get_user_by_username(db, user.username):
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Username already exists")
        if crud.get_user_by_email(db, user.email):
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email already exists")
        return crud.create_user(db, user)

    # Login service
    def login(self, db: Session, user: schemas.UserLogin):
        db_user = crud.verify_user(db, user.username, user.password)
        if not db_user:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
        access_token = self.create_access_token({"sub": db_user.username})
        refresh_token = self.create_refresh_token({"sub": db_user.username})
        return {
            "access_token": access_token,
            "refresh_token": refresh_token,
            "token_type": "bearer"
        }

    # JWT token creation
    def create_access_token(self, data: dict):
        to_encode = data.copy()
        expire = datetime.utcnow() + timedelta(minutes=self.ACCESS_TOKEN_EXPIRE_MINUTES)
        to_encode.update({"exp": expire})
        encoded_jwt = jwt.encode(to_encode, self.SECRET_KEY, algorithm=self.ALGORITHM)
        return encoded_jwt

    # Create refresh token
    def create_refresh_token(self, data: dict):
        to_encode = data.copy()
        expire = datetime.utcnow() + timedelta(days=self.REFRESH_TOKEN_EXPIRE_DAYS)
        to_encode.update({"exp": expire})
        encoded_jwt = jwt.encode(to_encode, self.REFRESH_SECRET_KEY, algorithm=self.ALGORITHM)
        return encoded_jwt

    # JWT token decoding (for signout or protected endpoints)
    def decode_access_token(self, token: str):
        try:
            payload = jwt.decode(token, self.SECRET_KEY, algorithms=[self.ALGORITHM])
            return payload.get("sub")
        except jwt.PyJWTError:
            return None

    # Decode refresh token
    def decode_refresh_token(self, token: str):
        try:
            payload = jwt.decode(token, self.REFRESH_SECRET_KEY, algorithms=[self.ALGORITHM])
            return payload.get("sub")
        except jwt.PyJWTError:
            return None

    # Service for refreshing access token
    def refresh_access_token_service(self, refresh_token: str):
        username = self.decode_refresh_token(refresh_token)
        if not username:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid or expired refresh token")
        access_token = self.create_access_token({"sub": username})
        return {"access_token": access_token, "token_type": "bearer"}
