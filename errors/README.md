# Error Catalog — `clonerd-com/status-clonerd-com`

Adopter-owned diagnostic catalog for `status.clonerd.com` (`wellmanifest/logs`).

Each stable runtime error code has exactly one `errors/{CODE}.md` runbook with
the situation, meaning, safe resolution, verification, prohibited shortcuts and
related event types. This catalog is intentionally empty while the status
service exposes telemetry through `incidents.json` and `/status.json` without
stable application-specific error codes.

| Code | Component | Cause & Runbook |
| --- | --- | --- |
| _(none registered)_ | | |

When a stable code is introduced, register it here and add its matching runbook
in the same change. Do not invent codes that the runtime does not emit.
