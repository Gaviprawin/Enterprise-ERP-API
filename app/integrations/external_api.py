import requests


class ExternalAPI:

    BASE_URL = "https://jsonplaceholder.typicode.com"

    def get_posts(self):

        response = requests.get(
            f"{self.BASE_URL}/posts"
        )

        return response.json()

    def get_post(
        self,
        post_id: int
    ):

        response = requests.get(
            f"{self.BASE_URL}/posts/{post_id}"
        )

        return response.json()


integration = ExternalAPI()