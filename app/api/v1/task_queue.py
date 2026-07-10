from fastapi import APIRouter

from app.background.task_queue import task_queue
from app.schemas.task_queue_schema import (
    TaskCreate,
    TaskResponse
)

router = APIRouter(
    prefix="/task-queue",
    tags=["Task Queue"]
)


@router.post(
    "/",
    response_model=TaskResponse
)
def add_task(
    task: TaskCreate
):

    return task_queue.add_task(
        task.task_name
    )


@router.get("/")
def get_tasks():

    return task_queue.get_tasks()


@router.post("/process")
def process_task():

    return task_queue.process_next_task()