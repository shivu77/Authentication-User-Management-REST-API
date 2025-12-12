import os
from datetime import datetime, timedelta
from typing import Dict, Any

from dotenv import load_dotenv
import jwt

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY", "")
ALGORITHM = os.getenv("ALGORITHM", "HS256")

# Default refresh token expiration: 7 days
DEFAULT_REFRESH_EXPIRE_DAYS = int(os.getenv("REFRESH_TOKEN_EXPIRE_DAYS", "7"))


def generate_refresh_token(user_id: int, expires_delta: timedelta | None = None) -> str:
    expire = datetime.utcnow() + (expires_delta if expires_delta else timedelta(days=DEFAULT_REFRESH_EXPIRE_DAYS))
    payload: Dict[str, Any] = {"id": user_id, "type": "refresh", "exp": expire}
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)


def verify_refresh_token(token: str) -> Dict[str, Any]:
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        if payload.get("type") != "refresh":
            raise jwt.InvalidTokenError("Invalid token type")
        return payload
    except jwt.ExpiredSignatureError as e:
        raise e
    except jwt.InvalidTokenError as e:
        raise e


def rotate_refresh_token(old_token: str) -> str:
    payload = verify_refresh_token(old_token)
    user_id = payload.get("id")
    if not isinstance(user_id, int):
        raise jwt.InvalidTokenError("Invalid user id in token")
    return generate_refresh_token(user_id)

