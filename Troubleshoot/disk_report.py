import psutil

def generate_disk_report():
    """Gather Disk stats using psutil."""
    disks = psutil.disk_partitions()
    lines = []
    for d in disks:
        try:
            usage = psutil.disk_usage(d.mountpoint)
            lines.append(f"""
            Disk: {d.device}
            - Mountpoint: {d.mountpoint}
            - File System: {d.fstype}
            - Total: {usage.total / (1024**3):.2f} GB
            - Used: {usage.used / (1024**3):.2f} GB
            - Free: {usage.free / (1024**3):.2f} GB
            - Usage: {usage.percent}%
            """)
        except PermissionError:
            lines.append(f"Disk: {d.device} (Permission denied)")
    return "\n".join(lines)
