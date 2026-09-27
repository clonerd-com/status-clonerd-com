import importlib.util
import json
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent

_spec = importlib.util.spec_from_file_location("generate_incidents", REPO_ROOT / "scripts" / "generate-incidents.py")
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)

calculate_sla = _mod.calculate_sla
generate_database = _mod.generate_database


def test_sla_calculation_zero_downtime():
    res = calculate_sla([])
    assert res["uptime_pct"] == 100.0
    assert res["total_downtime_minutes"] == 0
    assert res["maintenance_minutes"] == 0


def test_sla_calculation_excludes_maintenance():
    incidents = [
        {"date": "2026-01-01", "type": "maintenance", "duration_min": 120},
        {"date": "2026-01-02", "type": "warn", "duration_min": 24},
        {"date": "2026-01-03", "type": "ddos", "duration_min": 10},
    ]
    res = calculate_sla(incidents)
    # Downtime = 24 + 10 = 34 min. Maintenance = 120 min.
    assert res["total_downtime_minutes"] == 34
    assert res["maintenance_minutes"] == 120
    assert res["ddos_minutes"] == 10
    # (525600 - 34) / 525600 = 99.9935... -> 99.994%
    assert res["uptime_pct"] == 99.994


def test_generate_database_matches_status_json():
    status_file = REPO_ROOT / "status.json"
    status_data, incidents_data = generate_database(status_file)

    assert status_data["schema"] == "wellmanifest.status/v1"
    assert incidents_data["schema"] == "wellmanifest.incidents/v1"
    assert incidents_data["uptime_pct"] >= 99.98
    assert len(incidents_data["incidents"]) >= 3


def test_cli_generate_incidents_verify():
    script = REPO_ROOT / "scripts" / "generate-incidents.py"
    proc = subprocess.run(
        [sys.executable, str(script), "--verify"],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 0, f"Script failed: {proc.stderr}"
    assert "Verification OK" in proc.stdout


def test_html_markup_and_script_integration():
    index_html = (REPO_ROOT / "index.html").read_text(encoding="utf-8")
    assert "id=\"incident-history-card\"" in index_html
    assert "id=\"incident-table-body\"" in index_html
    assert "id=\"sla-dynamic-badge\"" in index_html
    assert "function calculateSLA" in index_html
    assert "function renderIncidentsTable" in index_html
    assert "/v1/status/incidents" in index_html


def test_openapi_spec_includes_incidents_endpoint():
    openapi_file = REPO_ROOT / "openapi.yaml"
    data = yaml.safe_load(openapi_file.read_text(encoding="utf-8"))

    assert "/v1/status/incidents" in data["paths"]
    assert "IncidentDatabase" in data["components"]["schemas"]
    assert "IncidentRecord" in data["components"]["schemas"]
