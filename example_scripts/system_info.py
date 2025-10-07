# System Information Script
import platform
import psutil
import datetime
import os

print("=" * 50)
print("SYSTEM INFORMATION REPORT")
print("=" * 50)

# Basic system info
print(f"System: {platform.system()}")
print(f"Release: {platform.release()}")
print(f"Version: {platform.version()}")
print(f"Machine: {platform.machine()}")
print(f"Processor: {platform.processor()}")

# Current date and time
print(f"\nCurrent Date/Time: {datetime.datetime.now()}")

# Memory information
memory = psutil.virtual_memory()
print(f"\nMemory Information:")
print(f"Total: {memory.total / (1024**3):.2f} GB")
print(f"Available: {memory.available / (1024**3):.2f} GB")
print(f"Used: {memory.used / (1024**3):.2f} GB")
print(f"Percentage: {memory.percent}%")

# Disk information
print(f"\nDisk Information:")
for partition in psutil.disk_partitions():
    try:
        partition_usage = psutil.disk_usage(partition.mountpoint)
        print(f"Drive {partition.device}:")
        print(f"  Total: {partition_usage.total / (1024**3):.2f} GB")
        print(f"  Used: {partition_usage.used / (1024**3):.2f} GB")
        print(f"  Free: {partition_usage.free / (1024**3):.2f} GB")
        print(f"  Percentage: {(partition_usage.used / partition_usage.total) * 100:.1f}%")
    except PermissionError:
        print(f"Drive {partition.device}: Access Denied")

# CPU information
print(f"\nCPU Information:")
print(f"Physical cores: {psutil.cpu_count(logical=False)}")
print(f"Total cores: {psutil.cpu_count(logical=True)}")
print(f"CPU Usage: {psutil.cpu_percent(interval=1)}%")

print("\n" + "=" * 50)
print("Report completed successfully!")
