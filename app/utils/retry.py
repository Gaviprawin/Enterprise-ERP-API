import time
from functools import wraps


def retry(max_retries=3, delay=2):
    def decorator(func):

        @wraps(func)
        def wrapper(*args, **kwargs):

            attempts = 0

            while attempts < max_retries:

                try:
                    return func(*args, **kwargs)

                except Exception as e:

                    attempts += 1

                    print(
                        f"Retry {attempts}/{max_retries} failed: {e}"
                    )

                    if attempts == max_retries:
                        raise

                    time.sleep(delay)

        return wrapper

    return decorator