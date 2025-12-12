from datetime import datetime, timedelta
from typing import Optional, List

from fastapi import APIRouter, Depends, HTTPException, status, Header
from sqlalchemy.orm import Session

from app.config.database import get_db
from app.models.user import User
from app.models.refresh_token import RefreshToken
from app.schemas.auth_schema import RefreshTokenRequest
from app.schemas.user_schema import UserResponse
from app.utils.auth import create_access_token, get_current_user_id
from app.utils.refresh_token import verify_refresh_token, rotate_refresh_token, generate_refresh_token
from app.utils.rbac import require_role

router = APIRouter()


@router.post("/refresh")
def refresh_token(payload: RefreshTokenRequest, db: Session = Depends(get_db)):
    token = payload.refresh_token
    if not token:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Refresh token required")
    try:
        decoded = verify_refresh_token(token)
    except Exception:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid or expired refresh token")

    user_id = decoded.get("id")
    if not isinstance(user_id, int):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token payload")

    record = db.query(RefreshToken).filter(RefreshToken.token == token).first()
    if record and record.revoked:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Refresh token revoked")

    new_access = create_access_token({"id": user_id})
    new_refresh = rotate_refresh_token(token)

    # Persist rotated refresh token
    expires_at = datetime.utcnow() + timedelta(days=7)
    new_record = RefreshToken(user_id=user_id, token=new_refresh, expires_at=expires_at, revoked=False)
    db.add(new_record)
    if record:
        record.revoked = True
        db.add(record)
    db.commit()

    return {"access_token": new_access, "refresh_token": new_refresh}


@router.post("/logout")
def logout(payload: RefreshTokenRequest, db: Session = Depends(get_db)):
    token = payload.refresh_token
    if not token:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Refresh token required")
    record = db.query(RefreshToken).filter(RefreshToken.token == token).first()
    if record:
        record.revoked = True
        db.add(record)
        db.commit()
    return {"message": "Logged out"}


@router.get("/admin/users", response_model=List[UserResponse])
def list_users_admin(authorization: Optional[str] = Header(None), db: Session = Depends(get_db)):
    if not authorization:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Authorization header missing")
    try:
        user_id = get_current_user_id(authorization)
    except Exception:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid or expired token")
    if not user_id:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token payload")

    current_user = db.query(User).filter(User.id == user_id).first()
    if not current_user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    require_role("admin")(current_user)

    users = db.query(User).all()
    return users

