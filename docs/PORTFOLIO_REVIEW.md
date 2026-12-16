# Portfolio and security review - 16 December 2026

Scope: default-branch implementation, reachable repository histories, authorship and source notices. Provider/private-key pattern scans found no matches in 32 historical blobs. Pattern scanning is limited; it is not a guarantee that every possible secret is absent. No shared provider credential or paid API is needed.

Replaced sleeping worker threads with one cancellable Tk.after callback; pause preserves remaining time, repeated resume cannot create duplicate callbacks, and the reminder countdown no longer sleeps in the UI thread. Added 1-240-minute validation, malformed-settings handling and a larger window for all controls. Settings remain local.

Validation: 3 Tkinter regression tests pass (repeated pause/resume, invalid intervals and nonblocking reminder). Tests suppress sound. No web branch was merged and no clinical benefit is claimed.


## Licence follow-up - 16 December 2026

Current code licence: MIT (original application). This supersedes the earlier no-code-licence snapshot where applicable. Contributor history, external copyright notices and permission-pending asset exclusions remain. Read LICENSE, LICENSES.md and CREDITS.md. No third-party permission is represented as granted merely by adding this licence.
