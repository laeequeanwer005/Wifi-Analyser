"""Relate persistence for WiFi scans and speed-test history.

The application uses a private local store by default. Set
WIFI_ANALYSER_RELATE_STORE to use a separate store for synthetic demo data.
"""
from __future__ import annotations

import os
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

os.environ.setdefault("RELATE_SNAPSHOT_FORMAT", "json")

PROJECT_DIR = Path(__file__).resolve().parent
STORE_PATH = Path(
    os.environ.get(
        "WIFI_ANALYSER_RELATE_STORE",
        str(PROJECT_DIR / "data" / "relate_store"),
    )
).expanduser()
if not STORE_PATH.is_absolute():
    STORE_PATH = (PROJECT_DIR / STORE_PATH).resolve()

DEVICE_ID = os.environ.get("WIFI_ANALYSER_DEVICE_ID", "local-device")


def _connect():
    try:
        import relate
    except ImportError as exc:
        raise RuntimeError(
            "Relate is not installed. Run: pip install -r requirements.txt"
        ) from exc

    STORE_PATH.parent.mkdir(parents=True, exist_ok=True)
    return relate.connect(str(STORE_PATH))


def initialize_store() -> None:
    """Create/open the persistent Relate directory store."""
    with _connect() as conn:
        conn.execute("RETURN 1 AS ready")


def _number_or_none(value: Any):
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def record_scan(networks: list[dict[str, Any]], source: str = "live") -> str:
    """Persist one scan session and its discovered network relationships."""
    scan_id = str(uuid.uuid4())
    scanned_at = datetime.now(timezone.utc).isoformat()
    clean_networks = networks or []

    with _connect() as conn:
        conn.execute(
            """
            MERGE (d:Device {id: $device_id})
            SET d.name = $device_name
            CREATE (s:ScanSession {
                id: $scan_id,
                scanned_at: $scanned_at,
                network_count: $network_count,
                source: $source
            })
            CREATE (d)-[:PERFORMED]->(s)
            """,
            {
                "device_id": DEVICE_ID,
                "device_name": "This computer",
                "scan_id": scan_id,
                "scanned_at": scanned_at,
                "network_count": len(clean_networks),
                "source": source,
            },
        )

        for item in clean_networks:
            ssid = str(item.get("SSID") or "<hidden>")
            security = str(item.get("Security") or "Unknown")
            signal = str(item.get("Signal") or "Unknown")
            conn.execute(
                """
                MERGE (n:Network {ssid: $ssid, security: $security})
                WITH n
                MATCH (s:ScanSession {id: $scan_id})
                MERGE (s)-[r:DISCOVERED]->(n)
                SET r.signal = $signal, r.observed_at = $observed_at
                """,
                {
                    "ssid": ssid,
                    "security": security,
                    "scan_id": scan_id,
                    "signal": signal,
                    "observed_at": scanned_at,
                },
            )

    return scan_id


def record_speed_test(
    result: dict[str, Any],
    ssid: str = "Unknown",
    security: str = "Unknown",
    source: str = "live",
) -> str:
    """Persist a speed-test measurement and connect it to the WiFi network."""
    test_id = str(uuid.uuid4())
    tested_at = datetime.now(timezone.utc).isoformat()

    with _connect() as conn:
        conn.execute(
            """
            MERGE (d:Device {id: $device_id})
            SET d.name = $device_name
            MERGE (n:Network {ssid: $ssid, security: $security})
            CREATE (t:SpeedTest {
                id: $test_id,
                tested_at: $tested_at,
                download_mbps: $download,
                upload_mbps: $upload,
                ping_ms: $ping,
                source: $source
            })
            CREATE (d)-[:RECORDED]->(t)
            CREATE (t)-[:MEASURED_ON]->(n)
            """,
            {
                "device_id": DEVICE_ID,
                "device_name": "This computer",
                "ssid": ssid or "Unknown",
                "security": security or "Unknown",
                "test_id": test_id,
                "tested_at": tested_at,
                "download": _number_or_none(result.get("download")),
                "upload": _number_or_none(result.get("upload")),
                "ping": _number_or_none(result.get("ping")),
                "source": source,
            },
        )

    return test_id


def get_graph_summary() -> dict[str, int]:
    with _connect() as conn:
        row = conn.execute(
            """
            MATCH (n)
            OPTIONAL MATCH (n)-[r]->()
            RETURN count(DISTINCT n) AS nodes, count(r) AS relationships
            """
        ).single()
    return {"nodes": int(row["nodes"]), "relationships": int(row["relationships"])}


def get_recent_scans(limit: int = 10) -> list[dict[str, Any]]:
    limit = max(1, min(int(limit), 100))
    with _connect() as conn:
        rows = conn.execute(
            "MATCH (s:ScanSession) "
            "RETURN s.id AS id, s.scanned_at AS scanned_at, "
            "s.network_count AS network_count, s.source AS source "
            f"ORDER BY s.scanned_at DESC LIMIT {limit}"
        ).fetchall()
    return [dict(row) for row in rows]


def get_recent_speed_tests(limit: int = 10) -> list[dict[str, Any]]:
    limit = max(1, min(int(limit), 100))
    with _connect() as conn:
        rows = conn.execute(
            "MATCH (t:SpeedTest)-[:MEASURED_ON]->(n:Network) "
            "RETURN t.tested_at AS tested_at, t.download_mbps AS download, "
            "t.upload_mbps AS upload, t.ping_ms AS ping, "
            "n.ssid AS ssid, t.source AS source "
            f"ORDER BY t.tested_at DESC LIMIT {limit}"
        ).fetchall()
    return [dict(row) for row in rows]
