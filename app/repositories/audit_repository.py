from sqlalchemy.orm import Session

from app.models.audit_log_model import AuditLog


class AuditRepository:

    def create_log(
        self,
        db: Session,
        action: str,
        module: str,
        username: str
    ):

        log = AuditLog(
            action=action,
            module=module,
            username=username
        )

        db.add(log)
        db.commit()

        return log


repository = AuditRepository()