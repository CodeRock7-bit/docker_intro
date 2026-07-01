import time
import random
import datetime
import os


os.makedirs('/data', exist_ok=True)
filepath = '/data/sensor_logs.txt'

print("Sensor simulator started...", flush=True)

while True:
    temp = round(random.uniform(20.0, 35.0), 2)
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = f"[{timestamp}] Temp: {temp}°C\n"
    
    with open(filepath, 'a') as f:
        f.write(log_entry)
        
    print(f"[Sensor] Generated: {log_entry.strip()}", flush=True)
    time.sleep(2)

