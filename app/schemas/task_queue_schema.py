from pydantic import BaseModel


class TaskCreate(BaseModel):
    task_name: str


class TaskResponse(BaseModel):
    id: int
    task_name: str
    status: str