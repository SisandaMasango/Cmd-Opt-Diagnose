import psutil

def generate_cpu_report():
    """Gather CPU stats using psutil."""
    cpu_cores = psutil.cpu_count(logical=False)
    cpu_threads = psutil.cpu_count(logical=True)
    cpu_percent_per_core = psutil.cpu_percent(interval=1, percpu=True)
    cpu_percent_total = sum(cpu_percent_per_core) / len(cpu_percent_per_core)

    return f"""
    CPU Report:
    - CPU cores: {cpu_cores}
    - CPU threads: {cpu_threads}
    - Total CPU usage: {cpu_percent_total:.1f}%
    - Per-core usage: {', '.join([f'Core {i}: {p}%' for i, p in enumerate(cpu_percent_per_core)])}
    """
