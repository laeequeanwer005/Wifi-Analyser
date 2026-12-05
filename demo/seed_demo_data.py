"""Create clearly labelled synthetic graph data for a judge/demo walkthrough.

Run from the repository root:
    python demo/seed_demo_data.py

This writes to data/relate_store/. It does not use or expose your real SSID.
"""
from relate_store import record_scan, record_speed_test

record_scan(
    [
        {"SSID": "Demo-Home-WiFi", "Signal": "92%", "Security": "WPA2-Personal"},
        {"SSID": "Demo-Office-WiFi", "Signal": "76%", "Security": "WPA3-Personal"},
        {"SSID": "Demo-Guest-WiFi", "Signal": "48%", "Security": "WPA2-Personal"},
    ],
    source="demo",
)

record_speed_test(
    {"download": 92.4, "upload": 38.7, "ping": 14.2},
    ssid="Demo-Home-WiFi",
    security="WPA2-Personal",
    source="demo",
)

print("Synthetic demo graph written to data/relate_store/.")
print("Launch the app and open Network History to inspect it.")
