from datetime import datetime

from pydantic import BaseModel


class ScheduleJobCreate(BaseModel):
    job_name: str
    schedule_time: datetime


class ScheduleJobResponse(BaseModel):
    id: int
    job_name: str
    schedule_time: datetime
    status: str