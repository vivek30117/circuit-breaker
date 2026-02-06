from fastapi import FastAPI
import time
import random

app = FastAPI()

MAX_RETRIES = 5

@app.get("/retry")
def retry_operation():
    attempt = 0
    delay = 1

    while attempt < MAX_RETRIES:
        success = random.choice([True, False])  # simulate failure/success

        if success:
            return {
                "status": "SUCCESS",
                "attempt": attempt + 1
            }

        time.sleep(delay)
        delay *= 2
        attempt += 1

    return {
        "status": "FAILED",
        "attempts": MAX_RETRIES
    }
