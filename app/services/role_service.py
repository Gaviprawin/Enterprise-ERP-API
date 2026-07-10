from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.repositories.role_repository import RoleRepository

repository = RoleRepository()


class RoleService:

    def assign_role(
        self,
        db: Session,
        user_id: int,
        role_name: str
    ):

        role = repository.get_role_by_name(
            db,
            role_name
        )

        if not role:

            raise HTTPException(
                status_code=404,
                detail="Role Not Found"
            )

        return repository.assign_role(
            db,
            user_id,
            role.id
        )


service = RoleService()