import psutil
import time

# Get CPU usage every 1 second
print(f"CPU Percent: {psutil.cpu_percent(interval=1)}%")

# Get virtual memory usage details
memory = psutil.virtual_memory()
print(f"Total Memory: {memory.total / (1024**3):.2f} GB")
print(f"Used Memory: {memory.used / (1024**3):.2f} GB")
print(f"Memory Usage Percent: {memory.percent}%")

# List all running processes
print("Running processes:")
for proc in psutil.process_iter(['pid', 'name', 'username']):
    print(f"PID: {proc.info['pid']}, Name: {proc.info['name']}, User: {proc.info['username']}")
