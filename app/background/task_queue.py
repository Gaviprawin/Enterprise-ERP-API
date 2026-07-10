from app.schemas.task_queue_schema import TaskResponse


class TaskQueue:

    def __init__(self):

        self.tasks = []

        self.counter = 1

    def add_task(
        self,
        task_name: str
    ):

        task = {
            "id": self.counter,
            "task_name": task_name,
            "status": "PENDING"
        }

        self.tasks.append(task)

        self.counter += 1

        return task

    def get_tasks(self):

        return self.tasks

    def process_next_task(self):

        for task in self.tasks:

            if task["status"] == "PENDING":

                task["status"] = "COMPLETED"

                return task

        return {
            "message": "No pending tasks"
        }


task_queue = TaskQueue()