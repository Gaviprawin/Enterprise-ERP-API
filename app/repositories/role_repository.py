from sqlalchemy.orm import Session

from app.models.role_model import Role
from app.models.user_role_model import UserRole


class RoleRepository:

    def get_role_by_name(
        self,
        db: Session,
        role_name: str
    ):

        return db.query(Role).filter(
            Role.name == role_name
        ).first()

    def assign_role(
        self,
        db: Session,
        user_id: int,
        role_id: int
    ):

        assignment = UserRole(
            user_id=user_id,
            role_id=role_id
        )

        db.add(assignment)

        db.commit()

        db.refresh(assignment)

        return assignment