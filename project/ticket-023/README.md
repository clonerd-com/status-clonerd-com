# Ticket 023: Register errors path ownership in governance manifest

- **ID**: ticket-023
- **Owner**: unresolved:human
- **Status**: IN_PROGRESS
- **Workflow state**: EDIT
- **Created**: 2026-12-15

## Goal and scope

Add the adopter-owned `errors/README.md` catalog required by
`wellmanifest/logs` and register `errors/**` under the governance workstream so
`wellman check` no longer reports `GOV-LOGS-MISSING` / `GOV-SCOPE-001`.

## Acceptance criteria

- [x] AC-01: `errors/README.md` documents the error catalog and registration process.
- [x] AC-02: `errors/**` is owned by the governance workstream in `.governance/manifest.json`.
- [x] AC-03: `wellman check` reports 0 errors and `./project/governance-check.sh` passes.

## Tracking boundary

This directory contains the minimal reviewed intent. Optional participant prose
and raw command logs are not required delivery output.
