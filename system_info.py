import psutil

def get_system_info():
    return {
        "cpu": psutil.cpu_percent(interval=0.5),
        "ram": psutil.virtual_memory().percent,
        "download": round(psutil.net_io_counters().bytes_recv / (1024 * 1024), 2),
        "upload": round(psutil.net_io_counters().bytes_sent / (1024 * 1024), 2)
    }