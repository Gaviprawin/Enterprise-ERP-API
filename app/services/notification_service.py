from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.notification_model import Notification

from app.repositories.notification_repository import repository


class NotificationService:


    def create(
        self,
        db: Session,
        request
    ):

        notification = Notification(

            user_id=request.user_id,

            title=request.title,

            message=request.message,

            notification_type=request.notification_type

        )

        return repository.create(
            db,
            notification
        )


    def get_all(
        self,
        db: Session
    ):

        return repository.get_all(db)


    def get_by_id(
        self,
        db: Session,
        notification_id: int
    ):

        notification = repository.get_by_id(
            db,
            notification_id
        )

        if not notification:

            raise HTTPException(
                status_code=404,
                detail="Notification not found"
            )

        return notification


    def mark_as_read(
        self,
        db: Session,
        notification_id: int
    ):

        notification = repository.get_by_id(
            db,
            notification_id
        )

        if not notification:

            raise HTTPException(
                status_code=404,
                detail="Notification not found"
            )

        notification.is_read = True

        db.commit()

        db.refresh(notification)

        return notification


    def delete(
        self,
        db: Session,
        notification_id: int
    ):

        notification = repository.get_by_id(
            db,
            notification_id
        )

        if not notification:

            raise HTTPException(
                status_code=404,
                detail="Notification not found"
            )

        repository.delete(
            db,
            notification
        )

        return {
            "message": "Notification deleted successfully"
        }


service = NotificationService()