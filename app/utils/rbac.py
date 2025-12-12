from fastapi import HTTPException, status


def require_role(required_role: str):
    def decorator(current_user):
        if getattr(current_user, "role", None) != required_role:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Insufficient permissions")
        return current_user

    return decorator

