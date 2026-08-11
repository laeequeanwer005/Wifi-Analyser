import subprocess
import re


def get_network_info():
    try:
        output = subprocess.check_output(
            "ipconfig /all",
            shell=True,
            text=True,
            encoding="utf-8",
            errors="ignore"
        )

        ipv4 = re.search(r"IPv4 Address.*?:\s*([\d.]+)", output)
        gateway = re.search(r"Default Gateway.*?:\s*([\d.]+)", output)
        dns = re.search(r"DNS Servers.*?:\s*([\d.]+)", output)
        mac = re.search(r"Physical Address.*?:\s*([A-F0-9\-]+)", output)

        return {
            "IPv4": ipv4.group(1) if ipv4 else "Unknown",
            "Gateway": gateway.group(1) if gateway else "Unknown",
            "DNS": dns.group(1) if dns else "Unknown",
            "MAC": mac.group(1) if mac else "Unknown"
        }

    except:
        return {
            "IPv4": "Unknown",
            "Gateway": "Unknown",
            "DNS": "Unknown",
            "MAC": "Unknown"
        }


if __name__ == "__main__":
    print(get_network_info())