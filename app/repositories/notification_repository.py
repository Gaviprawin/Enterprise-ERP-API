from sqlalchemy.orm import Session

from app.models.notification_model import Notification


class NotificationRepository:


    def create(
        self,
        db: Session,
        notification: Notification
    ):

        db.add(notification)

        db.commit()

        db.refresh(notification)

        return notification


    def get_all(
        self,
        db: Session
    ):

        return (
            db.query(Notification)
            .order_by(Notification.id.desc())
            .all()
        )


    def get_by_id(
        self,
        db: Session,
        notification_id: int
    ):

        return (
            db.query(Notification)
            .filter(Notification.id == notification_id)
            .first()
        )


    def delete(
        self,
        db: Session,
        notification: Notification
    ):

        db.delete(notification)

        db.commit()


repository = NotificationRepository()