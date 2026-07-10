from sqlalchemy.orm import Session

from app.repositories.audit_repository import repository


class AuditService:

    def log(
        self,
        db: Session,
        action: str,
        module: str,
        username: str
    ):

        return repository.create_log(
            db,
            action,
            module,
            username
        )


service = AuditService()