import shutil

total, used, free = shutil.disk_usage("/")
percent = used / total * 100

if percent > 80:
    print(f"WARNING: Disk usage high: {percent:.1f}%")
else:
    print(f"Disk usage OK: {percent:.1f}%")
