# Ticket 024: Record protected baseline adoption evidence

- **ID**: ticket-024
- **Owner**: unresolved:human
- **Status**: IN_PROGRESS
- **Workflow state**: EDIT
- **Created**: 2026-12-15

## Goal and scope

Record real protected-conformance evidence for the baseline profile now that
`main` is protected and requires the exact governance checks.

## Acceptance criteria

- [x] AC-01: `main` requires `governance / enforce` and `governance / remote lifecycle` with strict status checks.
- [x] AC-02: Branch-protection evidence is captured under `.governance/`.
- [x] AC-03: All baseline packs have S3/S4 adoption records with managed digests.
- [x] AC-04: `standard_pack_check --strict`, `wellman check` and governance check pass.

## Tracking boundary

This directory contains the minimal reviewed intent. Optional participant prose
and raw command logs are not required delivery output.
