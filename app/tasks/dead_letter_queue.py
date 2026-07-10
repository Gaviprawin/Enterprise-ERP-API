dead_letter_queue = []


def move_to_dead_letter(task_name: str, reason: str):
    dead_letter_queue.append(
        {
            "task": task_name,
            "reason": reason
        }
    )


def get_dead_letter_queue():
    return dead_letter_queue