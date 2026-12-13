import psutil
import time

limit = 80

def get_stats():# takes the data and hands over to stat
    return {
        "CPU": psutil.cpu_percent(interval=1),
        "RAM": psutil.virtual_memory().percent,
        "Disk": psutil.disk_usage("/").percent,
    }

def get_temperature():
    try:
        temps = psutil.sensors_temperatures()
        return temps["cpu_thermal"][0].current
    except (AttributeError, KeyError, IndexError):
        return None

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
    temp = get_temperature()
    if temp is None:
        print("Temperature: not available")
    else:
        print("Temperature:", temp, "°C")
    time.sleep(2)
