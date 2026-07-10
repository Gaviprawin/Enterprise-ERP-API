from app.tasks.dead_letter_queue import move_to_dead_letter


def process_batch(items):

    success = []
    failed = []

    for item in items:

        try:

            if item < 0:
                raise Exception("Invalid Item")

            success.append(item)

        except Exception as e:

            failed.append(item)

            move_to_dead_letter(
                task_name=f"Batch Item {item}",
                reason=str(e)
            )

    return {
        "processed": success,
        "failed": failed
    }