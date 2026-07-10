from sqlalchemy.orm import Session

from app.models.file_upload_model import FileUpload


class FileUploadRepository:

    def create(
        self,
        db: Session,
        file: FileUpload
    ):

        db.add(file)
        db.commit()
        db.refresh(file)

        return file


    def get_all(
        self,
        db: Session
    ):

        return (
            db.query(FileUpload)
            .order_by(FileUpload.id.desc())
            .all()
        )


    def get_by_id(
        self,
        db: Session,
        file_id: int
    ):

        return (
            db.query(FileUpload)
            .filter(FileUpload.id == file_id)
            .first()
        )


    def delete(
        self,
        db: Session,
        file: FileUpload
    ):

        db.delete(file)
        db.commit()


repository = FileUploadRepository()