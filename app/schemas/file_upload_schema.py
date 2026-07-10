from datetime import datetime
from pydantic import BaseModel
from pydantic import ConfigDict


class FileResponse(BaseModel):

    id: int

    file_name: str

    file_path: str

    content_type: str

    uploaded_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )