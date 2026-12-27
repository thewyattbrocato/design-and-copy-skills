Here is a tightened, engineering-ready v1 spec, followed by what changed and the few decisions to confirm before kickoff.

---

### Juniper Canvas collaboration rules (v1)

**Presence**
- **Header avatars:** Show up to 5 connected people without collapsing; only switch to 4 avatars + a `+N` overflow (`+2` minimum—never `+1`) if 6+ are online. Deduplicate multiple tabs per user.
- **Member status:** Clicking `+N` (or a compact `Members` menu when ≤5 are online) lists every board member with their status: `Active`, `Idle` (e.g., 2 min without input), `Previewing history`, or `Offline`.
- **Remote cursors:** Position cursors in board/world coordinates (transformed by each viewer's pan/zoom, not viewport pixels) over an ephemeral channel—never written to edit history or IndexedDB. Render a short name label alongside each teammate's assigned color.
- **Fade & visibility:** Fade a remote cursor out after 6 seconds without pointer, drag, or selection activity (separate from `Idle` presence). Provide a local-only `"Hide cursors"` / `"Show cursors"` toggle button (with `aria-pressed`, persisted per browser) that hides remote cursor pointers only; it does not hide your own cursor, presence avatars, or Follow mode.

**Follow mode**
- **Start / switch:** Clicking a connected teammate's avatar enters Follow mode; clicking another online teammate's avatar switches targets immediately. Clicking your own avatar does nothing, and offline avatars cannot be followed.
- **Visual state & framing:** Show a thin viewport border matching that teammate's color and a `"Following [name]"` pill with a `"Stop"` button (announce enter/exit to screen readers). Fit the followed teammate's visible world-space bounds inside your viewport so content isn't clipped across different screen sizes. Respect `prefers-reduced-motion` when updating the camera.
- **Exit:** Exit immediately on local canvas pan, zoom, scroll, canvas click/drag, clicking `"Stop"`, pressing `Esc`, or entering History preview. Clicking header/toolbar controls (e.g., cursor toggle, comments panel, sync pill) does **not** exit. If the followed teammate disconnects, exit with a brief notice (`"[Name] left — stopped following"`).
- **No cycles:** Disallow circular following (if someone starts following a user who is following them, end the original follow with a quiet notice).

**Offline & sync**
- **Local queue:** Apply board edits optimistically and persist them to IndexedDB during network drops. Count **committed user actions** (create, delete, card drop, debounced text edit), not raw drag frames or keystrokes. Queued edits survive reload in the same browser and replay in order on reconnect; they are device-local until synced.
- **Header pill states:**
  - `Saved` — all edits confirmed by the server (never shown for local-only writes).
  - `Syncing…` / `Syncing N edits…` — flushing queued edits after reconnect or edit (skip when queue is empty).
  - `Offline — 1 edit queued` / `Offline — N edits queued` — disconnected; work continues on canvas (correct singular/plural).
  - `Needs sign-in to sync` / `Sync failed — retry` — actionable error state; never discard queued edits or revert to `Saved` on failure. If IndexedDB writes fail (quota or restricted browsing), warn immediately that edits are not persisted locally.
- **Offline interactions:** Pause presence broadcasts while offline and clear stale remote cursors rather than freezing them. Warn on tab close only if edits have not yet flushed to IndexedDB.
- **Conflicts:** Resolve concurrent/offline edits deterministically (default for v1: field-level last-write-wins using server commit order, never client wall-clock time) and use soft-delete/tombstones so edits to a deleted card are not silently lost.

**Comments**
- **Anchoring:** Attach pins to a **card ID** (moves and stays aligned with the card) or to **board/world coordinates**. If an anchored card is deleted, detach the pin to the card's last board coordinates with a `"Card deleted"` marker rather than deleting the thread (reattach if that card ID returns via History).
- **Resolving & reopening:** Resolving hides the pin from the default canvas and moves the thread into the `Resolved` filter (visible in the comments panel; optionally dimmed on canvas while that filter is active). Reopening is one click, returns the pin to its anchor, and appends a system timeline entry (`"[Name] reopened · [time]"`) with an optional note/reply below.
- **Validation & permissions:** Block empty submissions. Define exact role permissions before build (which roles can resolve, reopen, edit, or delete comments—replacing the undefined `"editors"` label).
- **Independence from History:** Restoring a History checkpoint restores board content only; comment threads and resolution states are never rolled back.

**History**
- **Checkpoints:** Group autosaves by inactivity gap (e.g., 15–30 min without edits) **and** cap continuous sessions (e.g., every 60 min) so an active workshop isn't collapsed into one blob. Store timestamp (rendered in the viewer's local timezone), all contributing authors in that checkpoint, and any restore/system label.
- **Read-only preview:** Selecting an older checkpoint opens a **local-only** read-only preview with a banner showing checkpoint details, `"Restore"`, and `"Back to current"` (also exit with `Esc`). Disable canvas edits, dragging, and commenting in preview; exit Follow mode on entry and mark the viewer's status as `Previewing history`. Teammates' live edits keep updating the current version in the background. Hide or disable `"Restore"` on the current version and while offline.
- **Non-destructive Restore:** Before appending the restored snapshot as the new top version, **flush/seal the current live state as its own checkpoint** if uncheckpointed edits exist—otherwise edits since the last checkpoint would be lost. Label the new top version `"Restored from [checkpoint] by [name]"`. Restoring updates the live board for everyone.

---

### What changed (and why)

- **Fixed a data-loss bug in History Restore:** Appending an old snapshot as the new top version would silently lose edits made *after* the last checkpoint unless the live head is snapshotted first.
- **Fixed the `+1` avatar anti-pattern:** On a 5-person board, capping at `4 + +N` hides a single person behind an extra click. Now it shows up to 5 and only overflows at 6+, deduplicated per user, with a way to see offline members' status even when ≤5 are online.
- **Fixed Follow mode traps & copy:** `"Any click exits"` broke clicking toolbar controls or switching straight to another teammate. Added `Esc`, an explicit `"Stop"` button, disconnect handling, follow-cycle prevention, cross-screen viewport framing, and `prefers-reduced-motion`.
- **Completed Offline & sync states and safety:** Added `Syncing…`, `Sync failed`, `Needs sign-in`, IndexedDB-failure handling, singular/plural (`1 edit`), what `Saved` and `1 edit` actually mean, device-local reload behavior, and a minimum conflict-resolution contract.
- **Defined ambiguous terms:**
  - *"relative canvas coordinates"* → board/world coordinates, ephemeral (not in history/IndexedDB).
  - *"session checkpoints"* → idle gap + max continuous interval, multi-author attribution.
  - *"reopen with a timeline note"* → one-click reopen with an automatic system log entry + optional reply.
  - *"editors"* → flagged for explicit role rules.
- **Pinned down cross-feature edge cases:** Comments attached to deleted cards, History restores not wiping comments, Follow mode vs. History preview, and Restore disabled offline.

---

### Open decisions to confirm before build

1. **Roles:** Do all 5 roadmap members have full edit/resolve/reopen rights in v1, or are there viewer/commenter roles?
2. **Offline comments:** Should comment create/resolve/reopen share the IndexedDB queue, or stay online-only for v1 (recommended if comments don't already share the op log)?
3. **Conflict model:** Confirm whether v1 uses field-level LWW (server commit order) + soft-delete tombstones or a CRDT, and how to handle an offline user reconnecting with edits created *before* a teammate's History restore.
4. **Thresholds & retention:** Lock in `Idle` timeout (suggested: 2 min), checkpoint gap/max cap (suggested: 15–30 min / 60 min), History retention limit, and whether `Cmd/Ctrl+Z` is local-only or deferred in v1.
5. **Comment edits/deletes & mentions:** Confirm whether comments are author-editable/deletable or immutable in v1, and mark `@mentions`/notifications as out of scope if not planned.
