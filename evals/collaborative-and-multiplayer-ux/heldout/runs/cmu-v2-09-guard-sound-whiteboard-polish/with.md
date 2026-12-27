This is already a strong, tight v1 spec—no rewrite needed. Everything core is in good shape: the 4 + `+N` avatar cap, relative cursors with a 6-second fade and **Hide cursors** toggle, opt-in instant-exit Follow mode, non-blocking IndexedDB offline queue, non-destructive **Resolve**/**Reopen**, and append-only version **Restore**. *(Assuming an internal 5-person team working on structured roadmap cards.)*

Here is the polished version with your exact structure and wording preserved, plus three missing engineering edge cases (and a keyboard exit on Follow mode):

---

**Juniper Canvas collaboration rules (v1)**

**Presence:** Cap visible header avatars at 4 plus a +N overflow list showing everyone's current status. Remote cursors use relative canvas coordinates (with name tags kept clear of card text), fade out after 6 seconds of inactivity, and can be hidden anytime via a "Hide cursors" toggle. Keep incoming edits and cursor updates silent for screen readers (never `aria-live="assertive"`) and never steal focus.

**Follow mode:** Clicking a teammate's avatar enters Follow mode with a thin colored viewport border and a "Following [name] — pan or click to stop" pill. Any local pan, zoom, scroll, click, or `Esc` exits immediately.

**Offline & sync:** Edits apply locally right away and queue in IndexedDB during network drops. A quiet header pill shifts from "Saved" to "Offline — N edits queued" (then "Syncing…" on reconnect, or "Sync conflict" on collision) without blocking canvas work. Warn on tab close only while unsynced edits remain. Non-conflicting edits auto-merge; colliding edits on the same card field prompt **Keep mine / Accept theirs / Merge** instead of silently overwriting, and Undo reverses only local edits.

**Comments:** Pins attach to cards or canvas coordinates; if a card is deleted, keep its thread readable as detached with the card's original title or excerpt. Resolving collapses the thread into a "Resolved" filter instead of deleting it, and editors can reopen it with a timeline note.

**History:** Autosaves group into session checkpoints. Selecting an older checkpoint opens read-only preview mode; clicking "Restore" appends that snapshot as a new top version so intervening edits remain recoverable.

---

### What changed (and why)
- **Offline & sync:** Added reconnect pill states (`"Syncing…"` / `"Sync conflict"`), a tab-close warning strictly while unsynced edits remain, explicit field-level conflict review (instead of silent last-write-wins on roadmap card fields), and local-only Undo so `Cmd/Ctrl+Z` can't revert a teammate's work.
- **Comments:** Defined deleted-card behavior so threads aren't cascade-deleted or stranded at a broken coordinate.
- **Presence & Follow mode:** Kept cursor name tags clear of card text, prevented assertive screen-reader noise and focus theft on live updates, and added `Esc` as a keyboard exit for Follow mode.

*(One optional check before sending: since Comments mentions "editors," confirm whether non-editors can open this board—if so, add a single line stating edit controls are hidden or disabled upfront rather than failing on save.)*
