from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, EmailStr
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.middleware.auth_middleware import verify_bearer_token
from app.services.auth_service import issue_tokens, validate_credentials
from app.services.user_service import create_user, find_user_by_email
from app.utils.validators import is_strong_password

router = APIRouter()
ORDERS_SERVICE_URL = "http://orders-service:8001"


class RegisterRequest(BaseModel):
    email: EmailStr
    password: str
    full_name: str | None = None


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


@router.post("/register")
def register(payload: RegisterRequest, db: Session = Depends(get_db)):
    if not is_strong_password(payload.password):
        raise HTTPException(status_code=400, detail="Weak password")
    if find_user_by_email(db, payload.email):
        raise HTTPException(status_code=409, detail="User already exists")
    user = create_user(db, payload.email, payload.password, payload.full_name)
    return {"user_id": user.id, "email": user.email}


@router.post("/login")
def login(payload: LoginRequest, db: Session = Depends(get_db)):
    user = validate_credentials(db, payload.email, payload.password)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return issue_tokens(user.id)


@router.post("/refresh")
def refresh(token_payload=Depends(verify_bearer_token)):
    user_id = token_payload.get("sub")
    return issue_tokens(int(user_id))
