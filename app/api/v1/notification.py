from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.database.database import get_db

from app.schemas.notification_schema import NotificationCreate
from app.schemas.notification_schema import NotificationResponse

from app.services.notification_service import service


router = APIRouter(

    prefix="/notifications",

    tags=["Notifications"]

)


@router.post(
    "/",
    response_model=NotificationResponse
)
def create_notification(

    request: NotificationCreate,

    db: Session = Depends(get_db)

):

    return service.create(
        db,
        request
    )


@router.get(
    "/",
    response_model=list[NotificationResponse]
)
def get_notifications(

    db: Session = Depends(get_db)

):

    return service.get_all(db)


@router.get(
    "/{notification_id}",
    response_model=NotificationResponse
)
def get_notification(

    notification_id: int,

    db: Session = Depends(get_db)

):

    return service.get_by_id(
        db,
        notification_id
    )


@router.put(
    "/{notification_id}/read",
    response_model=NotificationResponse
)
def mark_read(

    notification_id: int,

    db: Session = Depends(get_db)

):

    return service.mark_as_read(
        db,
        notification_id
    )


@router.delete(
    "/{notification_id}"
)
def delete_notification(

    notification_id: int,

    db: Session = Depends(get_db)

):

    return service.delete(
        db,
        notification_id
    )