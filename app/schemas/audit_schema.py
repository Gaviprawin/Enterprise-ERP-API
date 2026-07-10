from pydantic import BaseModel


class AuditCreate(BaseModel):
    action: str
    module: str
    username: str