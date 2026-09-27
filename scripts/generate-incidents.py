#!/usr/bin/env python3
"""
Incident database manager and deterministic SLA uptime calculator.
Part of Clonerd status surface (wellmanifest.status/v1).
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

MINUTES_PER_YEAR = 525_600  # 365 * 24 * 60


def calculate_sla(incidents: List[Dict[str, Any]], year_minutes: int = MINUTES_PER_YEAR) -> Dict[str, Any]:
    total_downtime = 0
    total_maintenance = 0
    total_ddos = 0

    for inc in incidents:
        dur = int(inc.get("duration_min", 0))
        itype = inc.get("type", "warn")
        if itype == "maintenance":
            total_maintenance += dur
        else:
            total_downtime += dur
            if itype == "ddos":
                total_ddos += dur

    uptime_pct = round(((year_minutes - total_downtime) / year_minutes) * 100, 3)
    return {
        "year_minutes": year_minutes,
        "total_downtime_minutes": total_downtime,
        "maintenance_minutes": total_maintenance,
        "ddos_minutes": total_ddos,
        "uptime_pct": max(0.0, min(100.0, uptime_pct)),
    }


def generate_database(status_file: Path) -> Dict[str, Any]:
    if not status_file.exists():
        raise FileNotFoundError(f"Status file not found: {status_file}")

    with open(status_file, "r", encoding="utf-8") as f:
        data = json.load(f)

    annual = data.get("annual_uptime", {})
    incidents = annual.get("incidents", [])
    sla = calculate_sla(incidents)

    # Synchronize SLA uptime percentage back into annual_uptime
    annual["uptime_pct"] = sla["uptime_pct"]
    data["annual_uptime"] = annual

    incidents_payload = {
        "schema": "wellmanifest.incidents/v1",
        "year": annual.get("year", 2026),
        "uptime_pct": sla["uptime_pct"],
        "total_downtime_minutes": sla["total_downtime_minutes"],
        "maintenance_minutes": sla["maintenance_minutes"],
        "ddos_minutes": sla["ddos_minutes"],
        "incidents_count": len(incidents),
        "incidents": incidents,
        "sla_target_pct": 99.98,
        "sla_met": sla["uptime_pct"] >= 99.98,
    }
    return data, incidents_payload


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate and verify SLA incidents database.")
    parser.add_argument("--status-file", type=Path, default=Path("status.json"), help="Path to status.json")
    parser.add_argument("--public-dir", type=Path, default=Path("public"), help="Public assets directory")
    parser.add_argument("--verify", action="store_true", help="Verify SLA calculations without writing")
    parser.add_argument("--update", action="store_true", help="Update status.json and generate incidents.json")
    args = parser.parse_args()

    status_data, incidents_data = generate_database(args.status_file)
    sla_pct = incidents_data["uptime_pct"]
    print(f"Calculated SLA Uptime: {sla_pct}% (Downtime: {incidents_data['total_downtime_minutes']} min, Incidents: {incidents_data['incidents_count']})")

    if args.verify:
        current_pct = status_data.get("annual_uptime", {}).get("uptime_pct")
        if abs(current_pct - sla_pct) > 0.01:
            print(f"ERROR: status.json uptime_pct ({current_pct}%) differs from calculated SLA ({sla_pct}%)", file=sys.stderr)
            return 1
        print("Verification OK: SLA calculations are mathematically consistent.")
        return 0

    if args.update or not args.verify:
        # Write updated status.json
        with open(args.status_file, "w", encoding="utf-8") as f:
            json.dump(status_data, f, indent=2, ensure_ascii=False)
            f.write("\n")
        print(f"Updated {args.status_file}")

        # Update public/status.json and public/incidents.json if directory exists
        if args.public_dir.exists():
            pub_status = args.public_dir / "status.json"
            with open(pub_status, "w", encoding="utf-8") as f:
                json.dump(status_data, f, indent=2, ensure_ascii=False)
                f.write("\n")
            print(f"Updated {pub_status}")

            pub_incidents = args.public_dir / "incidents.json"
            with open(pub_incidents, "w", encoding="utf-8") as f:
                json.dump(incidents_data, f, indent=2, ensure_ascii=False)
                f.write("\n")
            print(f"Generated {pub_incidents}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
