from fastapi import Depends, HTTPException, status
from typing import List
from .models import UserRole
from .auth import get_current_user
from .models import User

def check_roles(allowed_roles: List[UserRole]):
    async def role_checker(current_user: User = Depends(get_current_user)):
        if current_user.role not in allowed_roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Operation not permitted"
            )
        return current_user
    return role_checker

# Common role-based dependencies
get_admin_user = check_roles([UserRole.ADMIN])
get_moderator_user = check_roles([UserRole.ADMIN, UserRole.MODERATOR])
get_active_user = check_roles([UserRole.ADMIN, UserRole.MODERATOR, UserRole.USER])
