from sqlalchemy.orm import Session

from app.services.user_service import find_user_by_email
from app.utils.hashing import verify_password
from app.utils.token import create_access_token, create_refresh_token


def validate_credentials(db: Session, email: str, password: str):
    user = find_user_by_email(db, email)
    if not user:
        return None
    if not verify_password(password, user.password_hash):
        return None
    return user


def issue_tokens(user_id: int):
    subject = str(user_id)
    return {
        "access_token": create_access_token(subject),
        "refresh_token": create_refresh_token(subject),
        "token_type": "bearer",
    }
