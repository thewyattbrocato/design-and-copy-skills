### Juniper Canvas collaboration rules (v1)

**Presence:** Cap visible header avatars at 4 plus a +N overflow list showing everyone's current status. Remote cursors use relative canvas coordinates, fade out after 6 seconds of inactivity, and can be hidden locally anytime via a "Hide cursors" toggle.

**Follow mode:** Clicking a teammate's avatar enters Follow mode with a thin colored viewport border and a "Following [name] — pan or click to stop" pill. Any local pan, zoom, scroll, or click exits immediately.

**Offline & sync:** Edits apply locally right away and queue in IndexedDB during network drops. A quiet header pill shifts from "Saved" to "Offline — N edits queued" without blocking canvas work; warn on tab close only while unsynced edits remain. On reconnect, drain the queue visibly ("Syncing N edits..." → "Saved") and route only colliding card/field edits to conflict review (Keep mine / Accept theirs / Merge) with a "Sync conflict (N)" pill—never silent last-write-wins. Scope Undo to the local user's own edits.

**Comments:** Pins attach to cards or canvas coordinates. If a target card is deleted, keep its thread readable as detached with the card's original title or excerpt. Resolving collapses the thread into a "Resolved" filter instead of deleting it, and editors can reopen it with a timeline note.

**History:** Autosaves group into session checkpoints. Selecting an older checkpoint opens read-only preview mode with a persistent top banner; clicking "Restore" appends that snapshot as a new top version so intervening edits remain recoverable.

---

**What already worked (left intact):** Your structure and core rules are strong—capped avatars with `+N` overflow, relative fading cursors with a hide toggle, opt-in follow mode with instant breakaway, non-blocking IndexedDB queuing, Resolve separated from Delete, and non-destructive history restore.

**What I fixed:**
- **Offline & sync:** Added tab-close warnings only while unsynced edits remain, visible reconnect queue draining, explicit conflict review *only* on colliding card/field edits (avoiding silent last-write-wins), and local-only `Undo`.
- **Comments:** Defined behavior when an anchored card is deleted so its thread survives as detached with its original title or excerpt rather than disappearing.
- **Minor clarifications:** Scoped `"Hide cursors"` as a local toggle (so one person doesn't hide cursors for the room) and added a persistent top banner to read-only history preview so it can't be mistaken for the live board.

*(Assumes all 5 teammates are internal editors; if view-only access, `@mentions`, or external sharing are added later, handle upfront disabled edit states, inline mention permission checks, and calm `aria-live` behavior then.)*
