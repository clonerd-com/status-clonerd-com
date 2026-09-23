# Ticket 001: integrate clonerd-nav unified cross domain navigation

- **ID**: ticket-001
- **Owner**: antigravity
- **Status**: IN_PROGRESS
- **Workflow state**: EDIT
- **Created**: 2026-09-23

`INTEGRATE_CLONERD_NAV_UNIFIED_CROSS_DOMAIN_NAVIGATION`: Integrate standardized `<clonerd-nav>` navigation into status-clonerd-com with operational probe dashboard.

## Goal and scope

1. Copy `clonerd-nav.js` and `nerd-mark.png` into `public/`.
2. Update `index.html` with:
   - `<clonerd-nav current="status" mark="public/nerd-mark.png">`
   - Noscript fallback header
   - Operational service availability cards and machine probe links (`/status`, `/status.json`)
3. Pass `./project/governance-check.sh` with 0 errors and 0 warnings.

## Acceptance criteria

- [x] AC-01: `public/clonerd-nav.js` is bundled in public directory.
- [x] AC-02: `index.html` renders `<clonerd-nav current="status">` with fallback noscript header.
- [x] AC-03: Status dashboard presents service indicators and machine probe links.
- [x] AC-04: `./project/governance-check.sh` passes with 0 errors and 0 warnings.

## Tracking boundary

This directory contains the minimal reviewed intent. Optional participant prose
and raw command logs are not required delivery output.
