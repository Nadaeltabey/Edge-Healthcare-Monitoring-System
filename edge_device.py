import random
import time

def read_sensor():
    return random.randint(60, 120)

def process_data(value):
    if value > 100:
        return "ALERT"
    return "NORMAL"

while True:
    data = read_sensor()
    status = process_data(data)
    print(f"Heart Rate: {data} -> {status}")
    time.sleep(2)
