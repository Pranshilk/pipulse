import psutil

def get_stats():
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