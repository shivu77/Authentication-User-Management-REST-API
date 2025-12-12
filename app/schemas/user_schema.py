from typing import Optional
from datetime import datetime
from pydantic import BaseModel, EmailStr, constr, validator


class UserCreate(BaseModel):
    email: EmailStr
    username: constr(min_length=3, max_length=50)
    password: constr(min_length=6)

    @validator("email", pre=True)
    def lower_email(cls, v):
        return v.lower() if isinstance(v, str) else v

    @validator("username")
    def no_spaces(cls, v):
        if " " in v:
            raise ValueError("Username cannot contain spaces")
        return v

    @validator("password")
    def password_min_security(cls, v):
        if len(v) < 6:
            raise ValueError("Password too weak")
        return v


class UserResponse(BaseModel):
    id: int
    email: EmailStr
    username: str
    is_active: bool
    created_at: datetime

    class Config:
        orm_mode = True


class UserUpdateOptional(BaseModel):
    email: Optional[EmailStr] = None
    username: Optional[str] = None
    password: Optional[str] = None

    @validator("email", pre=True)
    def lower_email_optional(cls, v):
        return v.lower() if isinstance(v, str) else v

    @validator("username")
    def no_spaces_optional(cls, v):
        if v is None:
            return v
        if " " in v:
            raise ValueError("Username cannot contain spaces")
        return v

    @validator("password")
    def password_min_security_optional(cls, v):
        if v is None:
            return v
        if len(v) < 6:
            raise ValueError("Password too weak")
        return v

