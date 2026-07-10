from fastapi import APIRouter, HTTPException

from app.scheduler.scheduler import scheduler
from app.schemas.scheduler_schema import (
    ScheduleJobCreate,
    ScheduleJobResponse
)

router = APIRouter(
    prefix="/scheduler",
    tags=["Scheduled Jobs"]
)


@router.post(
    "/",
    response_model=ScheduleJobResponse
)
def create_job(job: ScheduleJobCreate):

    return scheduler.create_job(
        job.job_name,
        job.schedule_time
    )


@router.get(
    "/",
    response_model=list[ScheduleJobResponse]
)
def get_jobs():

    return scheduler.get_jobs()


@router.put(
    "/run/{job_id}",
    response_model=ScheduleJobResponse
)
def run_job(job_id: int):

    job = scheduler.run_job(job_id)

    if job is None:
        raise HTTPException(
            status_code=404,
            detail="Job not found"
        )

    return job