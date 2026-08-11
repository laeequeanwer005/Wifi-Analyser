import subprocess


# ---------------- Connected WiFi ----------------

def get_wifi_info():
    wifi = {}

    output = subprocess.check_output(
        "netsh wlan show interfaces",
        shell=True,
        text=True,
        encoding="utf-8",
        errors="ignore"
    )

    for line in output.splitlines():

        if ":" in line:
            key, value = line.split(":", 1)
            wifi[key.strip()] = value.strip()

    return {
        "SSID": wifi.get("SSID", "Unknown"),
        "Signal": wifi.get("Signal", "Unknown"),
        "Radio": wifi.get("Radio type", "Unknown"),
        "Channel": wifi.get("Channel", "Unknown"),
        "Profile": wifi.get("Profile", "Unknown")
    }


# ---------------- Nearby Networks ----------------

def scan_wifi_networks():

    output = subprocess.check_output(
        "netsh wlan show networks mode=bssid",
        shell=True,
        text=True,
        encoding="utf-8",
        errors="ignore"
    )

    networks = []
    current = {}

    for line in output.splitlines():

        line = line.strip()

        if line.startswith("SSID "):

            if current:
                networks.append(current)

            current = {}

            current["SSID"] = line.split(":", 1)[1].strip()

        elif line.startswith("Authentication"):

            current["Security"] = line.split(":", 1)[1].strip()

        elif line.startswith("Signal"):

            current["Signal"] = line.split(":", 1)[1].strip()

    if current:
        networks.append(current)

    return networks


# ---------------- Test ----------------

if __name__ == "__main__":

    print("Connected WiFi")
    print(get_wifi_info())

    print("\nNearby Networks")
    print(scan_wifi_networks())