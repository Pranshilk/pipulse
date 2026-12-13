import psutil
name = "Pranshil"
limit = 80
ram = psutil.virtual_memory().percent
print(name+ "'s PiPulse")
print("RAM",ram,"%")

if ram > limit:
    print("warning: RAM usage is high!")
else:
    print("RAM usage are okay")
    
cpu = psutil.cpu_percent(interval=1)
print("CPU:", cpu, "%")

if cpu > limit:
    print("Warning: CPU is high!")
else:
    print("Cpu is okay")

disk = psutil.disk_usage("/").percent
if disk > limit:
    print("Warning: Disk usage is high!")
else:
    print("Disk usage is okay")
