import psutil
import time

name = "Pranshil"
limit = 80

while True:
    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory().percent
    disk = psutil.disk_usage("/").percent

    print(name + "'s PiPulse")

    print("CPU:", cpu, "%")
    if cpu > limit:
        print("Warning: CPU usage is high!")
    else:
        print("CPU usage is okay")

    print("RAM:", ram, "%")
    if ram > limit:
        print("Warning: RAM usage is high!")
    else:
        print("RAM usage is okay")

    print("Disk:", disk, "%")
    if disk > limit:
        print("Warning: Disk usage is high!")
    else:
        print("Disk usage is okay")

    time.sleep(2)
