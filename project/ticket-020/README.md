# Ticket 020: Fix mobile horizontal overflow and polish status B2B copy

- **ID**: ticket-020
- **Owner**: tom-sapletta-com
- **Status**: IN_PROGRESS
- **Workflow state**: EDIT
- **Created**: 2026-12-14

## Goal and scope

Close the unclosed `.cal-legend-swatch {` CSS block in `index.html` (which broke `.healing-card`, `.novnc-card`, `.incident-history-card`, and `.incident-table-wrapper { overflow-x: auto }` causing 272px horizontal overflow on mobile viewports), replace undefined CSS variables `--card`/`--radius` on `.incident-history-card` with `--surface`/`14px`, and polish developer jargon (`CoW`, `Paxlet/Merkle`, `paragon`) into clean B2B Polish while preserving all DOM IDs and SSE logic.

## Acceptance criteria

- [x] AC-01: Mobile (`390×844`) and desktop (`1440×900`) viewports render with `overflowX: 0` and active `.incident-table-wrapper { overflow-x: auto }`.
- [x] AC-02: `pytest -q tests/test_incidents.py`, `./project/governance-check.sh`, and `wellman check` pass with 0 errors.

## Tracking boundary

This directory contains the minimal reviewed intent. Optional participant prose
and raw command logs are not required delivery output.
