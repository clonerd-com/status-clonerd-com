# Ticket 022: Fix SSE /status/stream text/html console error with content-type preflight

- **ID**: ticket-022
- **Status**: IN_PROGRESS
- **Workflow state**: EDIT
- **Created**: 2026-12-15

## Goal and scope

On `status.clonerd.com` Caddy serves `/status/stream` through `try_files`, so the
request returns HTTP 200 `text/html` and the browser logs an EventSource MIME
error before falling back to polling. Probe the response `Content-Type` before
opening EventSource and switch directly to the existing 15s polling mode when the
endpoint is not a real SSE stream.

## Acceptance criteria

- [x] AC-01: EventSource is only opened after a `text/event-stream` response is observed.
- [x] AC-02: A text/html fallback produces no EventSource or MIME console error and keeps 15s polling.
- [x] AC-03: Real SSE transient failure still uses bounded backoff and recovery.
- [x] AC-04: Browser suite, source checks and `./project/governance-check.sh` pass.
