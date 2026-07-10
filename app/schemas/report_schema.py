from pydantic import BaseModel
from datetime import datetime


class ReportResponse(BaseModel):
    message: str


class ScheduledReportResponse(BaseModel):
    module: str
    scheduled_at: datetime
    status: str