import platform
import shutil
import datetime

total, used, free = shutil.disk_usage("/")
gb = 1024 ** 3

print("=== System Report ===")
print(f"Computer name : {platform.node()}")
print(f"Operating sys : {platform.system()} {platform.release()}")
print(f"Disk free : {free // gb} GB of {total // gb} GB")
print(f"Checked at : {datetime.datetime.now():%Y-%m-%d %H:%M}")

if free / total < 0.15:
    print("WARNING: less than 15% disk space left!")
else:
    print("Disk space OK")