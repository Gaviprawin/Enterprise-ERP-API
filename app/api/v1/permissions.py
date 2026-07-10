from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.database.database import get_db

from app.services.permission_service import service

router = APIRouter(
    prefix="/permissions",
    tags=["Permissions"]
)


@router.post("/assign/{role_name}/{permission_name}")
def assign_permission(
    role_name: str,
    permission_name: str,
    db: Session = Depends(get_db)
):

    return service.assign_permission(
        db,
        role_name,
        permission_name
    )