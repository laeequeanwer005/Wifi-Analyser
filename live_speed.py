import psutil
import time

old = psutil.net_io_counters()

def get_live_speed():
    global old

    new = psutil.net_io_counters()

    download = new.bytes_recv - old.bytes_recv
    upload = new.bytes_sent - old.bytes_sent

    old = new

    return {
        "download": round(download / 1024 / 1024, 2),
        "upload": round(upload / 1024 / 1024, 2)
    }