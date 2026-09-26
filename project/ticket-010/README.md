# Ticket 010: Align annual calendar months and update real status incidents

- **ID**: ticket-010
- **Owner**: unresolved:human
- **Status**: IN_PROGRESS
- **Workflow state**: EDIT
- **Created**: 2026-09-26

## Goal and scope

Fix the month header alignment bug in the annual uptime calendar on `status.clonerd.com` and synchronize real platform uptime incidents in `status.json`.

## Acceptance criteria

- [x] AC-01: Calendar month labels are accurately aligned to the week columns based on the Thursday ISO sample day, eliminating the cumulative 4-week drift.
- [x] AC-02: Local date formatting is used in the calendar loop to prevent timezone offset shifts.
- [x] AC-03: Real platform incidents for 2026 are included in `status.json`.
- [x] AC-04: Passes `./project/governance-check.sh`.

## Tracking boundary

This directory contains the minimal reviewed intent. Optional participant prose
and raw command logs are not required delivery output.
