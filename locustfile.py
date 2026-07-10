from locust import HttpUser, task, between


class ERPUser(HttpUser):

    wait_time = between(1, 2)

    @task
    def home(self):
        self.client.get("/")

    @task
    def health(self):
        self.client.get("/health/")