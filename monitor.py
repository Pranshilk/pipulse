import psutil
import time

limit = 80

def get_stats():# takes the data and hands over to stat
    return {
        "CPU": psutil.cpu_percent(interval=1),
        "RAM": psutil.virtual_memory().percent,
        "Disk": psutil.disk_usage("/").percent,
    }

def show(label, value):
    print(label, value, "%")
    if value > limit:
        print("Warning:", label, "usage is high!")
    else:
        print(label, "usage is okay")

while True:
    stats = get_stats()
    print("Pranshil's PiPulse")
    for label, value in stats.items(): #goes through one pair at a time
        show(label, value)
    time.sleep(2)
