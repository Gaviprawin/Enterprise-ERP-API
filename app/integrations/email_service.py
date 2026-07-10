class EmailService:

    def send_email(
        self,
        to: str,
        subject: str
    ):

        return {
            "message": "Email Sent",
            "to": to,
            "subject": subject
        }


email_service = EmailService()