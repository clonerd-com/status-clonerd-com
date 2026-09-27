# Ticket 015: status-reliability-audit-fixes

- **ID**: ticket-015
- **Owner**: unresolved:human
- **Status**: IN_PROGRESS
- **Workflow state**: EDIT
- **Created**: 2026-09-27

## Goal and scope

Fix all reliability, telemetry, and UX audit findings on `status.clonerd.com`:
- **STATUS-01**: Fix `days_ddos = 0` being skipped in JavaScript (`value != null` checks across all counters).
- **STATUS-02**: Replace hardcoded initial values (`358`, `5`, `2`) with pending state placeholders (`--`), handle fetch error/timeout gracefully without fake green cards (`applyStatusError(err)`).
- **STATUS-03**: Restore overall status container with `#overall-dot`, `#overall-title`, `#overall-time`, and dynamic `#data-age-badge`.
- **STATUS-04**: Eliminate `calendarRendered` blocking flag so calendar updates dynamically on refresh; support multiple incidents per day in cell coloring and tooltip.
- **STATUS-05**: Add Uptime Measurement Methodology card explaining SLA 99.98% calculation, planned maintenance windows, and DDoS mitigation.
- **STATUS-06**: Separate core cloud services from client local mesh infrastructure and add synthetic E2E task execution probe (`synthetic_probe` with Paxlet receipt).

## Acceptance criteria

- [x] AC-01: `days_ddos = 0` displays 0 correctly without falling back to hardcoded numbers.
- [x] AC-02: Initial view displays pending placeholder `--` until probe data arrives; connection failures transition to unconfirmed status.
- [x] AC-03: Overall status header `#overall-title`, `#overall-time`, `#overall-dot`, and live data age badge `#data-age-badge` function continuously.
- [x] AC-04: Calendar supports multiple incidents per day and re-renders on data refresh.
- [x] AC-05: Methodology section clearly details SLA 99.98% calculation formula and maintenance policy.
- [x] AC-06: Clonerd Core Cloud services are isolated from client mesh nodes; synthetic task execution probe is reported with Merkle receipt.
- [x] AC-07: Governance check passes (`GOV-PASS: passed (0 errors, 0 warnings)`).

## Tracking boundary

This directory contains the minimal reviewed intent. Optional participant prose
and raw command logs are not required delivery output.
