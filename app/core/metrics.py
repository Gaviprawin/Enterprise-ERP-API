class Metrics:

    def __init__(self):
        self.total_requests = 0
        self.success_requests = 0
        self.failed_requests = 0

    def request(self):
        self.total_requests += 1

    def success(self):
        self.success_requests += 1

    def failed(self):
        self.failed_requests += 1

    def get_metrics(self):
        return {
            "total_requests": self.total_requests,
            "success_requests": self.success_requests,
            "failed_requests": self.failed_requests
        }


metrics = Metrics()