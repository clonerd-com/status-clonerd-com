# Ticket 014: Update clonerd-nav with fixed responsive dropdown

- **ID**: ticket-014
- **Owner**: unresolved:human
- **Status**: IN_PROGRESS
- **Workflow state**: EDIT
- **Created**: 2026-09-27

## Goal and scope

Update `public/clonerd-nav.js` with the upstream fix from `@clonerd/nav` (ticket-010):
1. Fix dropdown menu overflow where items in the 2-column grid spilled outside the card boundary.
2. Responsive `min(560px, calc(100vw - 32px))` width with `overflow: hidden`.
3. Strict `repeat(2, minmax(0, 1fr))` grid tracks with `min-width: 0` on service rows and ellipsis text truncation.

## Acceptance criteria

- [x] AC-01: `public/clonerd-nav.js` updated with responsive dropdown overflow fix.
- [x] AC-02: Dropdown menu renders without horizontal overflow or scrollbars.
- [x] AC-03: Scope is tracked in accordance with governance policies.

## Tracking boundary

This directory contains the minimal reviewed intent. Optional participant prose
and raw command logs are not required delivery output.
