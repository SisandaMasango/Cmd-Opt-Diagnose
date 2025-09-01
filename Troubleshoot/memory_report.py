import psutil

def generate_memory_report():
    """Gather Memory stats using psutil."""
    mem = psutil.virtual_memory()
    swap = psutil.swap_memory()
    return f"""
    Memory Report:
    - Total: {mem.total / (1024**3):.2f} GB
    - Used: {mem.used / (1024**3):.2f} GB
    - Free: {mem.available / (1024**3):.2f} GB
    - Usage: {mem.percent}%

    Swap:
    - Total: {swap.total / (1024**3):.2f} GB
    - Used: {swap.used / (1024**3):.2f} GB
    - Free: {swap.free / (1024**3):.2f} GB
    - Usage: {swap.percent}%
    """
