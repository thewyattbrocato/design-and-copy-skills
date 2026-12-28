This spec is already in great shape—bounded presence with a 6s cursor fade and hide toggle, instant-exit follow mode, non-blocking IndexedDB queueing, resolve-instead-of-delete comments, and append-only restore all get the core collaboration mechanics right.

Here is the polished version with your structure intact and only three high-impact edge cases filled in:

---

**Juniper Canvas collaboration rules (v1)**

**Presence:** Cap visible header avatars at 4 plus a `+N` overflow list showing everyone's current status. Remote cursors use relative canvas coordinates, fade out after 6 seconds of inactivity, and can be hidden anytime via a "Hide cursors" toggle.

**Follow mode:** Clicking a teammate's avatar enters Follow mode with a thin colored viewport border and a "Following [name] — pan or click to stop" pill. Any local pan, zoom, scroll, or click exits immediately.

**Offline & sync:** Edits apply locally right away, queue in IndexedDB during network drops, and keep Undo (`Cmd/Ctrl+Z`) scoped to the user's own edits. A quiet header pill shifts from "Saved" to "Offline — N edits queued" without blocking canvas work; warn on tab close only while edits remain queued. On reconnect, drain the queue visibly ("Syncing N edits…" → "Saved") and route same-field collisions to conflict review (**Keep mine** / **Accept theirs** / **Edit combined**) rather than silently overwriting.

**Comments:** Pins attach to cards or canvas coordinates; if an anchored card is deleted, keep the thread readable as detached with the card's last title or excerpt. Resolving collapses the thread into a "Resolved" filter instead of deleting it, and editors can reopen it with a timeline note.

**History:** Autosaves group into session checkpoints. Selecting an older checkpoint opens read-only preview mode with a persistent top bar (**Restore** / **Back to current**); clicking **Restore** appends that snapshot as a new top version recording who restored it, so intervening edits remain recoverable.

---

**What changed (and why)**
- **Offline & sync:** Added a tab-close warning strictly while unsynced edits remain (silent once synced), visible reconnect reconciliation with explicit conflict review instead of silent last-write-wins, and local-only Undo so `Cmd/Ctrl+Z` can't revert a teammate's edit.
- **Comments:** Specified detached preservation when a pinned card is deleted so context isn't lost or broken.
- **History:** Added the persistent preview top bar (so no one mistakes a snapshot for the live board) and restore attribution for auditability.

*Quick check before sending:* On a 5-person board, capping avatars at 4 puts the 5th person behind a `+1` chip that takes roughly the same space as an avatar—keep `4` if the board will grow past 5, or raise it to `5` if the team size is fixed.
