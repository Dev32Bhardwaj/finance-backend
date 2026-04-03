from fastapi import Depends, HTTPException
from .auth import get_current_user


def require_role(*roles):
    def wrapper(user=Depends(get_current_user)):
        if user.role not in roles:
            raise HTTPException(status_code=403, detail="Forbidden")
        return user
    return wrapper
