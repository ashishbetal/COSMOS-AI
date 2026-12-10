from fastapi import Depends, HTTPException, status

from auth.auth_dependency import get_current_user
from core.roles import Role


def require_role(required_role: Role):
    def role_checker(current_user=Depends(get_current_user)):
        user_role = current_user.get("role")

        if user_role != required_role.value:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You do not have permission to perform this action."
            )

        return current_user

    return role_checker