class PaymentGateway:

    def send_payment(
        self,
        amount: float
    ):

        return {
            "status": "SUCCESS",
            "amount": amount
        }


payment_gateway = PaymentGateway()