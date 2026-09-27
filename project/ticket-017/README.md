# Ticket 017: Handle app view and host item deep links with dedicated inspection card and app redirect bridge

- **ID**: ticket-017
- **Owner**: unresolved:human
- **Status**: IN_PROGRESS
- **Workflow state**: EDIT
- **Created**: 2026-09-27

## Goal and scope

Handle incoming application deep links on `status.clonerd.com` (such as `view=hosts&tab=detail&item=6be54c67-f568-41a3-a309-9896f2e23a78...`) gracefully by:
1. Detecting application routing parameters (`view=hosts`, `view=accounts`, `view=overview`, etc.).
2. Rendering a dedicated Host / Resource Inspection Card showing the node status and a direct call-to-action button to open the exact view in `app.clonerd.com`.
3. Providing an instant redirect bridge / banner so users landing on `status.clonerd.com` with app state can easily jump to `https://app.clonerd.com/...`.
4. Hardening the SSE stream handler (`setupLiveStream`) against non-event-stream MIME responses to prevent console errors.

## Acceptance criteria

- [x] AC-01: Detect `view=` and `item=` query parameters in `index.html` and render an App Deep Link banner & Host Inspection Card.
- [x] AC-02: Provide direct link button to `https://app.clonerd.com/{query}` preserving the entire state query string.
- [x] AC-03: Guard EventSource initialization so invalid SSE responses fail silently without error noise.
- [x] AC-04: Unit and integration tests verify query parameter handling and deep link bridge.
- [x] AC-05: Pass repository governance checks (`./project/governance-check.sh`).

## Tracking boundary

This directory contains the minimal reviewed intent. Optional participant prose
and raw command logs are not required delivery output.
