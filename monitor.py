import psutil
import time

name = ("Pranshil")
limit = 80

def show(label, value): #function that checks the usage depending on the component
    print(label, value, "%")
    if value > limit:
        print("Warning:", label, "usage is high!")
    else:
        print(label, "usage is okay")

while True:
    print(name + "'s pipulse")
    show("CPU", psutil.cpu_percent(interval=1))
    show("RAM", psutil.virtual_memory().percent)
    show("Disk", psutil.disk_usage("/").percent)
    time.sleep(2)
