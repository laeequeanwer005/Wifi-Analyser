"""Create synthetic graph data in demo/relate_store for a judge walkthrough.

Run from the repository root:
    python demo/seed_demo_data.py

The demo graph uses invented SSIDs and metrics, never your real WiFi details.
"""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
os.environ["WIFI_ANALYSER_RELATE_STORE"] = str(ROOT / "demo" / "relate_store")
os.environ.setdefault("RELATE_SNAPSHOT_FORMAT", "json")

from relate_store import record_scan, record_speed_test, get_graph_summary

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

print("Synthetic demo graph written to demo/relate_store/.")
print("Graph summary:", get_graph_summary())
print("Commit the generated graph.json so judges can inspect the persistent store.")
