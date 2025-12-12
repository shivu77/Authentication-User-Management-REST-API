from typing import Optional
from pydantic import BaseModel, EmailStr, constr, validator


class LoginRequest(BaseModel):
    email: EmailStr
    password: str

    @validator("email", pre=True)
    def lower_email(cls, v):
        return v.lower() if isinstance(v, str) else v


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


class TokenData(BaseModel):
    id: Optional[int] = None


class ChangePasswordRequest(BaseModel):
    old_password: str
    new_password: constr(min_length=6)

    @validator("new_password")
    def password_min_security(cls, v):
        if len(v) < 6:
            raise ValueError("Password too weak")
        return v


class RefreshTokenRequest(BaseModel):
    refresh_token: Optional[str] = None

