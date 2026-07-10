from app.tasks.batch_processing import process_batch
from app.tasks.dead_letter_queue import get_dead_letter_queue

items = [10, 20, -5, 30, -1, 50]

result = process_batch(items)

print(result)

print(get_dead_letter_queue())