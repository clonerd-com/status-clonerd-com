# Ticket 002: implement real time status probing and telemetry client

- **ID**: ticket-002
- **Owner**: antigravity
- **Status**: IN_PROGRESS
- **Workflow state**: EDIT
- **Created**: 2026-09-23

`IMPLEMENT_REAL_TIME_STATUS_PROBING_AND_TELEMETRY_CLIENT`: Implement machine-readable `status.json` and client-side reactive polling in status-clonerd-com.

## Goal and scope

1. Add `status.json` and `public/status.json` defining live telemetry schema (`wellmanifest.status/v1`).
2. Enhance `index.html` with:
   - Dynamic service status badges and latency indicators (`data-service`, `data-badge`, `data-latency`).
   - Manual refresh button ("Odśwież sondę") and periodic 15-second background polling.
   - Graceful fallback and live timestamp updates.
3. Pass `./project/governance-check.sh` with 0 errors and 0 warnings.

## Acceptance criteria

- [x] AC-01: `status.json` is served with structured operational telemetry.
- [x] AC-02: `index.html` dynamically queries status and updates UI badges and latency indicators.
- [x] AC-03: Governance check passes with 0 errors and 0 warnings.

## Tracking boundary

This directory contains the minimal reviewed intent. Optional participant prose
and raw command logs are not required delivery output.
