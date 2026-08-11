import requests


def get_public_info():
    try:
        data = requests.get(
            "https://ipinfo.io/json",
            timeout=5
        ).json()

        return {
            "ip": data.get("ip", "Unknown"),
            "isp": data.get("org", "Unknown")
        }

    except:
        return {
            "ip": "Offline",
            "isp": "Unknown"
        }