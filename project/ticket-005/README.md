# Ticket 005: standardize status documentation to wellmanifest docs v2

- **ID**: ticket-005
- **Owner**: agent:antigravity
- **Status**: IN_PROGRESS
- **Workflow state**: EDIT
- **Created**: 2026-09-25

## Goal and scope

Establish and standardize the documentation structure for `status.clonerd.com` according to `wellmanifest/docs` (Compact Profile v2, DOCS-009).
Create:
- `docs/README.md`: Central catalog index.
- `docs/FEATURE/ANNUAL_UPTIME_CALENDAR.md`: Annual 53-week GitHub-style uptime contribution grid with green/orange/red DDoS indicator semantics and `GET /status.json` telemetry schema.
- `docs/ARCHITECTURE/TELEMETRY_AND_PROBES.md`: Telemetry probing architecture, fail-safe isolation, SLA metrics, and CORS policy.

## Acceptance criteria

- [x] AC-01: `docs/README.md` created adhering to `wellmanifest/docs` v2.
- [x] AC-02: `docs/FEATURE/ANNUAL_UPTIME_CALENDAR.md` created with JSON frontmatter and 4 standard sections.
- [x] AC-03: `docs/ARCHITECTURE/TELEMETRY_AND_PROBES.md` created with JSON frontmatter and 4 standard sections.
- [x] AC-04: `./project/governance-check.sh` passes with 0 errors.

## Tracking boundary

This directory contains the minimal reviewed intent.
