# Frontend implementation

Start with the real route and one representative record. Map the data owner, supported platforms, controls and effects before changing markup. Match project primitives, tokens and naming. Prefer semantic controls and progressive enhancement to a new component framework.

1. Define a state table: trigger, visible message, available actions and exit. Distinguish stale, loading, empty, permission denied, offline and unknown outcomes. Keep drafts and filters after recoverable errors. Ensure an older response cannot replace newer results.
2. Keep one source of truth per field. For consequential mutations, explain the consequence before confirming, guard repeat activation, and reconcile uncertain outcomes before retrying. A disabled button cannot enforce server authorization or deduplicate backend operations.
3. Design from content constraints. Test the longest label, first and last record, incomplete data, narrow and wide layouts. Reflow around content, preserve comparison units, and reserve image space. Move secondary detail behind a reachable control rather than deleting it.
4. Connect every visible action. Keep routes, field names, analytics contracts, focus return and keyboard behavior unless the brief changes them. Avoid fake success messages. In prototypes, label simulated operations and support deterministic recoverable failures.
5. Trace the happy path and a failure through the rendered result. Recheck [accessibility](accessibility.md) and diagnose measured delays with [performance](performance.md).
