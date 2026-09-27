# Ticket 011: Fix calendar month alignment, add SSE live stream and defensive service mapping

- **ID**: ticket-011
- **Owner**: unresolved:human
- **Status**: IN_PROGRESS
- **Workflow state**: EDIT
- **Created**: 2026-09-26

## Goal and scope

Fix the month header alignment bug in the annual uptime calendar on `status.clonerd.com` (month labels shifting into October while current dates are late September), subscribe to live Server-Sent Events (`/status/stream`), support epoch seconds/milliseconds timestamps, and defensively map service telemetry without runtime errors.

## Acceptance criteria

- [x] AC-01: Calendar month labels are accurately aligned to the first full week (Monday <= 7) of each month with 28px collision prevention, keeping late September days under "Wrz".
- [x] AC-02: Live Server-Sent Events (`/status/stream`) listener is integrated with automatic reconnect and fallback to polling.
- [x] AC-03: Timestamps support both epoch seconds and milliseconds without defaulting to 1970.
- [x] AC-04: Status service cards are synthesized defensively from `data.services` or `data.domains` without throwing `TypeError`.
- [x] AC-05: Passes `./project/governance-check.sh`.

## Tracking boundary

This directory contains the minimal reviewed intent. Optional participant prose
and raw command logs are not required delivery output.
