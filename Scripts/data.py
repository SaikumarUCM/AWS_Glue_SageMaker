import csv
from datetime import datetime, timedelta
import random

filename = "sensor_data.csv"
start_time = datetime(2025, 8, 11, 8, 0)

with open(filename, mode='w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(["timestamp", "temperature", "humidity"])
    for i in range(120):  # 120 rows, 2 hours of data at 1-min intervals
        timestamp = start_time + timedelta(minutes=i)
        temperature = round(random.uniform(20.0, 30.0), 2)
        humidity = round(random.uniform(40, 60), 2)
        writer.writerow([timestamp.isoformat(), temperature, humidity])
