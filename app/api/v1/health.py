from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.services.health_service import service

router = APIRouter(
    prefix="/health",
    tags=["Health Check"]
)


@router.get("/")
def health_check(
    db: Session = Depends(get_db)
):

    return service.check_health(db)