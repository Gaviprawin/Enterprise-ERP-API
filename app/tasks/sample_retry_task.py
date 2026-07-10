from app.utils.retry import retry


@retry(max_retries=3, delay=2)
def process_payment():

    print("Processing Payment...")

    raise Exception("Gateway Timeout")