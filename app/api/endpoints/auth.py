from datetime import timedelta
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.auth import verify_password, create_access_token, create_refresh_token, verify_refresh_token
from app.core.config import settings
from app.db.database import get_db
from app.db.models import User
from app.schemas.schemas import LoginRequest, TokenPair, RefreshRequest, RefreshResponse

router = APIRouter()

@router.post("/login", response_model=TokenPair)
def login_for_access_token(login_data: LoginRequest, db: Session = Depends(get_db)):
    # Check if user exists by email or username
    user = db.query(User).filter(
        (User.email == login_data.email) | (User.username == login_data.email)
    ).first()
    
    if not user or not verify_password(login_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email/username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.email, "role": user.role},
        expires_delta=access_token_expires
    )
    refresh_token = create_refresh_token(
        data={"sub": user.email, "role": user.role}
    )
    
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user_role": user.role,
        "user_email": user.email,
        "refresh_token": refresh_token,
    }

@router.post("/refresh", response_model=RefreshResponse)
def refresh_tokens(body: RefreshRequest):
    payload = verify_refresh_token(body.refresh_token)
    email = payload.get("sub")
    role = payload.get("role")
    # Issue new access and rotate refresh
    new_access = create_access_token(data={"sub": email, "role": role})
    new_refresh = create_refresh_token(data={"sub": email, "role": role})
    return {"access_token": new_access, "refresh_token": new_refresh}