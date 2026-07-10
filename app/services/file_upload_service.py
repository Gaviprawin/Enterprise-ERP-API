import os
import shutil

from fastapi import UploadFile
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.models.file_upload_model import FileUpload

from app.repositories.file_upload_repository import repository


UPLOAD_FOLDER = "uploads"

os.makedirs(
    UPLOAD_FOLDER,
    exist_ok=True
)


class FileUploadService:

    def upload(
        self,
        db: Session,
        file: UploadFile
    ):

        file_path = os.path.join(
            UPLOAD_FOLDER,
            file.filename
        )

        with open(
            file_path,
            "wb"
        ) as buffer:

            shutil.copyfileobj(
                file.file,
                buffer
            )

        upload = FileUpload(

            file_name=file.filename,

            file_path=file_path,

            content_type=file.content_type

        )

        return repository.create(
            db,
            upload
        )


    def get_all(
        self,
        db: Session
    ):

        return repository.get_all(db)


    def get_by_id(
        self,
        db: Session,
        file_id: int
    ):

        upload = repository.get_by_id(
            db,
            file_id
        )

        if not upload:

            raise HTTPException(
                status_code=404,
                detail="File not found"
            )

        return upload


    def delete(
        self,
        db: Session,
        file_id: int
    ):

        upload = repository.get_by_id(
            db,
            file_id
        )

        if not upload:

            raise HTTPException(
                status_code=404,
                detail="File not found"
            )

        if os.path.exists(upload.file_path):

            os.remove(upload.file_path)

        repository.delete(
            db,
            upload
        )

        return {
            "message": "File deleted successfully"
        }


service = FileUploadService()