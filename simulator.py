import random
import time
from datetime import datetime

import requests

API_URL = "http://127.0.0.1:8000/readings"
METERS = ["M001", "M002", "M003"]


def send_reading(meter_id):
    reading = {
        "meter_id": meter_id,
        "ts": datetime.now().isoformat(timespec="seconds"),
        "kw": round(random.uniform(0.5, 7.0), 2),
    }
    try:
        response = requests.post(API_URL, json=reading, timeout=5)
        print(f"Sent {reading} -> {response.status_code}")
    except requests.exceptions.RequestException as error:
        print(f"Could not reach the API: {error}")


if __name__ == "__main__":
    print("Meter simulator started. Press Ctrl + C to stop.")
    while True:
        for meter in METERS:
            send_reading(meter)
        time.sleep(3)