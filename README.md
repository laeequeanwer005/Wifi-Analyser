# WiFi Analyser

A Python desktop application for scanning nearby wireless networks, inspecting network information, testing internet speed, and exploring network history with an embedded [Relate](https://relatedb.ai/) graph database.

## Features

- Nearby WiFi scanning (Windows `netsh`)
- Connected WiFi and system/network information
- Download, upload, and ping speed tests
- Live network throughput monitoring
- Persistent graph history for WiFi scan sessions and speed tests
- Network History screen showing graph counts and recent measurements

## How it uses Relate

WiFi Analyser embeds the Relate Python client (`relate-db`) in the desktop application. It stores scan sessions, discovered networks, devices, and speed-test measurements as a property graph.

The graph uses these node labels:

- `Device`
- `ScanSession`
- `Network`
- `SpeedTest`

And these relationships:

- `(:Device)-[:PERFORMED]->(:ScanSession)`
- `(:ScanSession)-[:DISCOVERED]->(:Network)`
- `(:Device)-[:RECORDED]->(:SpeedTest)`
- `(:SpeedTest)-[:MEASURED_ON]->(:Network)`

The application opens a persistent **directory store** at `data/relate_store/` by default. The store is created on first use and retains graph history between application runs. A separate synthetic judge/demo store can be generated at `demo/relate_store/`.

## Requirements

- Python 3.9+
- Windows for the current WiFi scanning and network-information commands
- Python dependencies from `requirements.txt`

## Setup

```bash
python -m venv .venv
```

Windows:

```powershell
.venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

## Create synthetic demo graph data

The seed script creates clearly labelled fictional networks and measurements. It does not collect or publish your real SSID.

```bash
python demo/seed_demo_data.py
```

This generates the persistent Relate directory at `demo/relate_store/`. The generated `graph.json` can be committed to the repository as the judge-inspectable demo store. Do not commit `data/relate_store/`, which is reserved for your private local history.

To open the application against the demo graph for a walkthrough, set the environment variable before launching:

PowerShell:

```powershell
$env:WIFI_ANALYSER_RELATE_STORE = "demo/relate_store"
python main.py
```

## Privacy

Local scan history may contain nearby WiFi network names and signal/security observations. The default `data/relate_store/` is excluded from Git. Only synthetic demo data should be committed for judging.

## Current platform note

The WiFi scanning and IP configuration modules use Windows commands (`netsh` and `ipconfig`). Cross-platform scanning is a future improvement.
