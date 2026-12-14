import time
from stats import get_stats, get_temperature

limit = 80

def show(label, value):
    print(label, value, "%")
    if value > limit:
        print("Warning:", label, "usage is high!")
    else:
        print(label, "usage is okay")

while True:
    print("Pranshil's PiPulse")
    for label, value in get_stats().items():
        show(label, value)

    temp = get_temperature()
    if temp is None:
        print("Temperature: not available")
    else:
        print("Temperature:", temp, "°C")
    time.sleep(2)
