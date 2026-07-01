import time
import os

filepath = '/data/sensor_logs.txt'
print("Logger service started. Waiting for sensor data...", flush=True)


while not os.path.exists(filepath):
    time.sleep(0.5)

with open(filepath, 'r') as f:
    
    f.seek(0, os.SEEK_END)
    
    while True:
        line = f.readline()
        if not line:
            time.sleep(0.1)  
            continue
        print(f"[Logger Recieved] -> {line.strip()}", flush=True)

