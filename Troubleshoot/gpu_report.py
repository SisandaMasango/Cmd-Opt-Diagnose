def generate_gpu_report():
    """Gather GPU stats (requires GPUtil or nvidia-smi)."""
    try:
        import GPUtil
        gpus = GPUtil.getGPUs()
        if not gpus:
            return "No GPU detected."

        lines = []
        for gpu in gpus:
            lines.append(f"""
            GPU: {gpu.name}
            - Memory Total: {gpu.memoryTotal} MB
            - Memory Free: {gpu.memoryFree} MB
            - Memory Used: {gpu.memoryUsed} MB
            - Load: {gpu.load*100:.1f}%
            - Temperature: {gpu.temperature} °C
            """)
        return "\n".join(lines)
    except Exception as e:
        return f"GPU info unavailable: {e}"
