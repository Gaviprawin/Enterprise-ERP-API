from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.dependencies.auth_dependency import get_current_user
from app.models.role_permission_model import RolePermission
from app.models.user_role_model import UserRole
from app.models.permission_model import Permission


def require_permission(permission_name: str):

    def permission_checker(
        current_user=Depends(get_current_user),
        db: Session = Depends(get_db)
    ):

        user_roles = db.query(UserRole).filter(
            UserRole.user_id == current_user.id
        ).all()

        role_ids = [role.role_id for role in user_roles]

        if not role_ids:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="No role assigned."
            )

        permission = db.query(Permission).filter(
            Permission.name == permission_name
        ).first()

        if permission is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Permission does not exist."
            )

        role_permission = db.query(RolePermission).filter(
            RolePermission.role_id.in_(role_ids),
            RolePermission.permission_id == permission.id
        ).first()

        if role_permission is None:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Permission Denied."
            )

        return current_user

    return permission_checker