from pydantic import BaseModel
from datetime import datetime
from pydantic import ConfigDict


class NotificationCreate(BaseModel):

    user_id: int

    title: str

    message: str

    notification_type: str = "INFO"


class NotificationResponse(BaseModel):

    id: int

    user_id: int

    title: str

    message: str

    notification_type: str

    is_read: bool

    created_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )