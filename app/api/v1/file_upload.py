from fastapi import APIRouter
from fastapi import Depends
from fastapi import UploadFile
from fastapi import File

from fastapi.responses import FileResponse

from sqlalchemy.orm import Session

from app.database.database import get_db

from app.schemas.file_upload_schema import FileResponse as FileSchema

from app.services.file_upload_service import service


router = APIRouter(

    prefix="/files",

    tags=["File Upload"]

)


@router.post(
    "/upload",
    response_model=FileSchema
)
def upload_file(

    file: UploadFile = File(...),

    db: Session = Depends(get_db)

):

    return service.upload(
        db,
        file
    )


@router.get(
    "/",
    response_model=list[FileSchema]
)
def get_files(

    db: Session = Depends(get_db)

):

    return service.get_all(db)


@router.get(
    "/{file_id}",
    response_model=FileSchema
)
def get_file(

    file_id: int,

    db: Session = Depends(get_db)

):

    return service.get_by_id(
        db,
        file_id
    )


@router.get(
    "/download/{file_id}"
)
def download_file(

    file_id: int,

    db: Session = Depends(get_db)

):

    upload = service.get_by_id(
        db,
        file_id
    )

    return FileResponse(

        path=upload.file_path,

        filename=upload.file_name,

        media_type=upload.content_type

    )


@router.delete(
    "/{file_id}"
)
def delete_file(

    file_id: int,

    db: Session = Depends(get_db)

):

    return service.delete(
        db,
        file_id
    )