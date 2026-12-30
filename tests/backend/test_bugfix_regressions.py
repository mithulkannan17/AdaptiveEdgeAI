"""
Regression tests for end-to-end dashboard/backend synchronization bugfixes.
"""

from __future__ import annotations

import importlib
from pathlib import Path
from fastapi.testclient import TestClient

from backend.database import RuntimeDatabase


def _create_isolated_client(tmp_path: Path, monkeypatch) -> tuple[TestClient, RuntimeDatabase]:
    db_file = tmp_path / "regression_runtime.db"
    database = RuntimeDatabase(database_path=db_file)
    module = importlib.import_module("backend.main")
    monkeypatch.setattr(module, "database", database)
    return TestClient(module.app), database


def test_insert_emergency_alert_preserves_ack_and_resolution_metadata(tmp_path: Path):
    db = RuntimeDatabase(tmp_path / "alerts_preserve.db")
    alert_id = "alert_preserve_001"

    db.insert_emergency_alert({
        "alert_id": alert_id,
        "device_id": "edge_node_001",
        "threat_type": "Chainsaw",
        "risk_level": "CRITICAL",
        "confidence": 0.94,
        "status": "ACKNOWLEDGED",
        "acknowledged_at": "2026-12-30T10:00:00Z",
        "acknowledged_by": "Ranger Vikram",
        "assigned_ranger_id": "rng_01",
        "assigned_ranger_name": "Vikram",
    })

    active = db.get_active_emergency_alerts(include_acknowledged=True)
    rec = next(a for a in active if a["alert_id"] == alert_id)
    assert rec["status"] == "ACKNOWLEDGED"
    assert rec["acknowledged_by"] == "Ranger Vikram"
    assert rec["acknowledged_at"] == "2026-12-30T10:00:00Z"
    assert rec["assigned_ranger_id"] == "rng_01"
    assert rec["assigned_ranger_name"] == "Vikram"


def test_dashboard_snapshot_strips_base64_photo_bloat(tmp_path: Path, monkeypatch):
    client, db = _create_isolated_client(tmp_path, monkeypatch)
    huge_b64 = "data:image/jpeg;base64," + ("A" * 50000)

    post_resp = client.post(
        "/api/v1/public/report",
        json={
            "reporter_name": "Visitor Test",
            "contact_info": "visitor@example.com",
            "threat_category": "Wildfire / Smoke Sighting",
            "description": "Smoke spotted near north trail.",
            "photo_filename": huge_b64,
            "location_lat": 12.2958,
            "location_lon": 76.6394,
        },
    )
    assert post_resp.status_code == 200
    report_id = post_resp.json()["report_id"]

    # Snapshot must strip base64 blobs
    snap_resp = client.get("/api/v1/edge/dashboard/snapshot")
    assert snap_resp.status_code == 200
    snap_data = snap_resp.json()
    matched = next(r for r in snap_data["citizen_reports"] if r["report_id"] == report_id)
    assert matched["photo_filename"] == "attached_photo"

    # Full reports endpoint must preserve original base64 photo
    full_resp = client.get("/api/v1/public/reports")
    assert full_resp.status_code == 200
    full_matched = next(r for r in full_resp.json()["reports"] if r["report_id"] == report_id)
    assert full_matched["photo_filename"] == huge_b64


def test_citizen_report_dispatch_resolve_and_archive_flow(tmp_path: Path, monkeypatch):
    client, db = _create_isolated_client(tmp_path, monkeypatch)
    rangers = db.get_field_rangers()
    assert len(rangers) > 0
    ranger = rangers[0]

    # 1. Submit citizen report
    sub = client.post(
        "/api/v1/public/report",
        json={
            "reporter_name": "Asha",
            "contact_info": "9999999999",
            "threat_category": "Illegal Tree Felling",
            "description": "Chainsaw heard near ridge.",
            "location_lat": 12.301,
            "location_lon": 76.641,
        },
    )
    assert sub.status_code == 200
    report_id = sub.json()["report_id"]

    # 2. Dispatch ranger via API
    disp = client.post(
        f"/api/v1/public/reports/{report_id}/dispatch",
        json={
            "ranger_id": ranger["ranger_id"],
            "ranger_name": ranger["name"],
            "dispatched_by": "Chief Ranger Sharma",
        },
    )
    assert disp.status_code == 200
    assert disp.json()["status"] == "DISPATCHED"

    rangers_mid = db.get_field_rangers()
    disp_ranger = next(r for r in rangers_mid if r["ranger_id"] == ranger["ranger_id"])
    assert disp_ranger["status"] == "RESPONDING"

    # 3. Resolve citizen report via API
    res = client.post(
        f"/api/v1/public/reports/{report_id}/resolve",
        json={
            "resolved_by": ranger["name"],
            "resolution_notes": "Site inspected and secured.",
        },
    )
    assert res.status_code == 200
    assert res.json()["status"] == "RESOLVED"

    # Ranger should be freed back to PATROL READY
    rangers_after = db.get_field_rangers()
    freed_ranger = next(r for r in rangers_after if r["ranger_id"] == ranger["ranger_id"])
    assert freed_ranger["status"] == "PATROL READY"
    assert freed_ranger["assigned_alert"] is None

    # Incident should appear in resolved archive endpoint
    arch = client.get("/api/v1/edge/incidents/resolved")
    assert arch.status_code == 200
    incidents = arch.json()["incidents"]
    archived = next(i for i in incidents if i["incident_id"] == report_id)
    assert archived["resolved_by"] == ranger["name"]
    assert archived["resolution_notes"] == "Site inspected and secured."


def test_hardware_readings_api_nested_and_flat(tmp_path: Path, monkeypatch):
    client, db = _create_isolated_client(tmp_path, monkeypatch)
    headers = {"X-API-Key": "aura_sentry_sec_key_99"}

    # 1. Flat payload ingestion
    flat_resp = client.post(
        "/api/v1/hardware/readings",
        headers=headers,
        json={
            "device_id": "esp32_hw_01",
            "temperature": 29.4,
            "humidity": 61.5,
            "light_level": 180.0,
            "battery_percent": 91.2,
            "battery_voltage": 4.05,
            "vibration_detected": False,
            "mq2_raw": 120,
            "mq2_adc_voltage": 0.10,
            "mq135_raw": 210,
            "mq135_adc_voltage": 0.17,
            "latitude": 12.2958,
            "longitude": 76.6394,
        },
    )
    assert flat_resp.status_code == 200
    flat_data = flat_resp.json()
    assert flat_data["success"] is True
    assert flat_data["readings"]["temperature"] == 29.4
    assert flat_data["readings"]["mq2_raw"] == 120

    # 2. Retrieve normalized Hardware Readings API
    get_resp = client.get("/api/v1/hardware/readings?device_id=esp32_hw_01")
    assert get_resp.status_code == 200
    get_data = get_resp.json()
    assert get_data["success"] is True
    assert get_data["is_live"] is True
    assert get_data["readings"]["temperature"] == 29.4
    assert get_data["readings"]["humidity"] == 61.5
    assert get_data["readings"]["mq135_raw"] == 210
    assert get_data["location"]["latitude"] == 12.2958

