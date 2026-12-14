import time
import csv #tool for reading and writing in python
from datetime import datetime #current date and time
from stats import get_stats, get_temperature

limit = 80
def save_reading(stats):
    with open("history.csv", "a", newline="") as file:
        writer = csv.writer(file)#opens writer inside the file
        writer.writerow([datetime.now(), stats["CPU"], stats["RAM"], stats["Disk"]])#writes a new row

def show(label, value):
    print(label, value, "%")
    if value > limit:
        print("Warning:", label, "usage is high!")
    else:
        print(label, "usage is okay")

while True:
    print("Pranshil's PiPulse")
    stats = get_stats()
    save_reading(stats)#saves the stats in csv file
    for label, value in stats.items():
        show(label, value)

    temp = get_temperature()
    if temp is None:
        print("Temperature: not available")
    else:
        print("Temperature:", temp, "°C")
    time.sleep(2)
