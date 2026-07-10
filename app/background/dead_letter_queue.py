class DeadLetterQueue:

    def start(self):
        return {
            "message": "Dead Letter Queue Ready"
        }


dead_letter_queue = DeadLetterQueue()