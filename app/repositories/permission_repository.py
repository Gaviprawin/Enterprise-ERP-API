from sqlalchemy.orm import Session

from app.models.permission_model import Permission
from app.models.role_permission_model import RolePermission


class PermissionRepository:

    def get_permission_by_name(
        self,
        db: Session,
        permission_name: str
    ):

        return db.query(Permission).filter(
            Permission.name == permission_name
        ).first()

    def assign_permission(
        self,
        db: Session,
        role_id: int,
        permission_id: int
    ):

        assignment = RolePermission(
            role_id=role_id,
            permission_id=permission_id
        )

        db.add(assignment)

        db.commit()

        db.refresh(assignment)

        return assignment