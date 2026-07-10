from sqlalchemy.orm import Session

from app.models.batch_model import Batch


class BatchRepository:

    def create(
        self,
        db: Session,
        batch: Batch
    ):
        db.add(batch)
        db.commit()
        db.refresh(batch)
        return batch

    def get_all(
        self,
        db: Session
    ):
        return db.query(Batch).all()

    def get_by_id(
        self,
        db: Session,
        batch_id: int
    ):
        return (
            db.query(Batch)
            .filter(Batch.id == batch_id)
            .first()
        )

    def get_by_batch_number(
        self,
        db: Session,
        batch_number: str
    ):
        return (
            db.query(Batch)
            .filter(Batch.batch_number == batch_number)
            .first()
        )

    def update(
        self,
        db: Session,
        batch: Batch
    ):
        db.commit()
        db.refresh(batch)
        return batch

    def delete(
        self,
        db: Session,
        batch: Batch
    ):
        db.delete(batch)
        db.commit()


repository = BatchRepository()