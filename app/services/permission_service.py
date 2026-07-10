from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.role_model import Role

from app.repositories.permission_repository import PermissionRepository

repository = PermissionRepository()


class PermissionService:

    def assign_permission(
        self,
        db: Session,
        role_name: str,
        permission_name: str
    ):

        role = db.query(Role).filter(
            Role.name == role_name
        ).first()

        if not role:

            raise HTTPException(
                status_code=404,
                detail="Role Not Found"
            )

        permission = repository.get_permission_by_name(
            db,
            permission_name
        )

        if not permission:

            raise HTTPException(
                status_code=404,
                detail="Permission Not Found"
            )

        return repository.assign_permission(
            db,
            role.id,
            permission.id
        )


service = PermissionService()