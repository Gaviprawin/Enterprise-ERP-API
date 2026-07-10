class WebhookService:

    def send_webhook(
        self,
        event: str
    ):

        return {
            "event": event,
            "status": "Delivered"
        }


webhook_service = WebhookService()