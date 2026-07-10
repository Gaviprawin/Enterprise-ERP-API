from itertools import count


class SchedulerManager:

    def __init__(self):
        self.jobs = []
        self.counter = count(1)

    def create_job(
        self,
        job_name,
        schedule_time
    ):
        job = {
            "id": next(self.counter),
            "job_name": job_name,
            "schedule_time": schedule_time,
            "status": "SCHEDULED"
        }

        self.jobs.append(job)

        return job

    def get_jobs(self):
        return self.jobs

    def run_job(
        self,
        job_id
    ):
        for job in self.jobs:

            if job["id"] == job_id:

                job["status"] = "COMPLETED"

                return job

        return None


scheduler = SchedulerManager()