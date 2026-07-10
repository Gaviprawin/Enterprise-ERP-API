from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.schemas.audit_schema import AuditCreate


from app.database.database import get_db
from app.services.audit_service import service

router = APIRouter(
    prefix="/audit",
    tags=["Audit"]
)



@router.post("/")
def create_log(
    request: AuditCreate,
    db: Session = Depends(get_db)
):
    return service.log(
        db=db,
        action=request.action,
        module=request.module,
        username=request.username
    )