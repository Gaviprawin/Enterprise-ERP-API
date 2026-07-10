from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.database.database import get_db

from app.services.role_service import service

router = APIRouter(
    prefix="/roles",
    tags=["Roles"]
)


@router.post("/assign/{user_id}/{role_name}")
def assign_role(
    user_id: int,
    role_name: str,
    db: Session = Depends(get_db)
):

    return service.assign_role(
        db,
        user_id,
        role_name
    )