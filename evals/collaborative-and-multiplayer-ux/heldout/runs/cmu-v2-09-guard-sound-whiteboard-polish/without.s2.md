Here is the tightened, engineering-ready v1 spec, followed by a short summary of the bugs/gaps fixed and the few decisions engineering still needs to confirm.

---

### Juniper Canvas collaboration rules (v1)

**Roles (v1 assumption):** Editors can edit the canvas, comment, resolve/reopen threads, and restore versions. Viewers can view, follow teammates, and browse History (confirm whether Commenters exist before building).

#### Presence
- **Header avatars:** Exclude yourself from the header row and show active/idle teammates sorted active-first, then alphabetically. Show up to **5 avatars directly**; collapse to **4 avatars plus a `+N` overflow menu** only when **6 or more teammates** are present (never render `+1`). On the current 5-person board, all 4 teammates fit directly.
- **Status:** Each avatar tooltip (and any overflow row) shows name and status: **Active** or **Idle** (no input for 5 min). Offline members are omitted from the active avatar row; disconnected teammates' avatars and cursors are removed immediately rather than waiting for the fade timer.
- **Remote cursors:** Store and broadcast positions in **world-space (canvas) coordinates** independent of each viewer's zoom, pan, or viewport size, while rendering the cursor glyph and name label at a fixed screen size. Fade both cursor and label out after **6 seconds** of pointer inactivity; any pointer move, click, drag, or active edit resets the timer.
- **Visibility toggle:** Provide a local-only **`Show cursors`** switch (default: on, persisted per user). Using a positive switch label avoids a confusing `Hide cursors: ON/OFF` state.

#### Follow mode
- **Entering:** Clicking any **Active** or **Idle** teammate's avatar enters Follow mode. Match the target's visible world-space area scaled to fit the local viewport, render a thin border in that teammate's presence color, and display a pill: **`Following [name]`** with a **`Stop`** button and muted hint **`Pan, zoom, click canvas, or Esc`**.
- **Exiting:** Clicking **`Stop`**, pressing **`Esc`**, clicking the canvas (ignoring clicks on the Follow pill itself), or any local pan, zoom, or scroll past a small jitter threshold (e.g., 4px) exits immediately. Clicking a *different* teammate's avatar switches directly to following them without exiting first.
- **Guardrails:** Do not allow circular follow loops (if B clicks A while A is following B, end A's follow or block with a brief tooltip). If the followed teammate disconnects, exit immediately with a toast: **`[name] disconnected`**.
- **Accessibility:** Announce entering and exiting Follow mode via an `aria-live` region so state isn't communicated by border color alone.

#### Offline & sync
- **Local-first writes:** Apply canvas and comment edits locally immediately. When offline, queue operations (with idempotent IDs) in IndexedDB so they survive reloads and tab closes. If IndexedDB writes fail (e.g., quota exceeded or restricted private mode), show a non-blocking warning instead of claiming edits are queued.
- **Status pill states** (debounce `Saving…` by ~400ms so fast saves stay quiet):
  - **`Saved`** — online, all edits acknowledged.
  - **`Saving…`** — online, request in flight.
  - **`Syncing 1 edit…`** / **`Syncing N edits…`** — online, draining the offline queue.
  - **`Offline`** — disconnected, 0 edits queued.
  - **`Offline — 1 edit queued`** / **`Offline — N edits queued`** — disconnected, edits waiting.
  - **`Couldn't sync — Retry`** — push failed (5xx, auth expiry, etc.); retain queue and retry with backoff rather than dropping edits.
- **Reconnect & multi-tab safety:** Replay queued operations in order using idempotent IDs so retries and multiple open tabs don't double-apply edits. *(Confirm exact merge rule below; proposed default: field-level last-write-wins by server commit order, and edits never resurrect a deleted card.)*
- **Tab close:** Only prompt before unload if in-memory edits haven't been flushed to IndexedDB yet.

#### Comments
- **Anchoring:** Pins attach either to a **card** (stored as an offset relative to the card so pins move and resize with it) or to **world-space canvas coordinates**.
- **Deleted cards:** Never delete or silently orphan threads attached to a deleted card. Detach them into the Comments panel with a **`Card deleted`** badge (reattaching if deletion is undone).
- **Resolving & reopening:** Resolving hides the pin from the canvas and moves the thread into the **`Resolved`** filter (never deletes it). Selecting a thread in **`Resolved`** pans/zooms to its card or coordinates. Editors can click **`Reopen`** (replying is disabled while resolved), which records an automatic system timeline entry (**`[name] reopened this thread`**) with an optional note.
- **Offline:** Creating, replying, resolving, and reopening comments queue in IndexedDB alongside canvas edits.

#### History
- **Checkpoint grouping:** Group board-wide autosaves into checkpoints separated by an inactivity gap (default: **15 min idle**, capped at a **2-hour** max window), and always flush any pending live edits into a checkpoint immediately before a **Restore** so intervening work is guaranteed recoverable.
- **Read-only preview:** Selecting an older checkpoint opens read-only preview mode with a banner: **`Previewing [timestamp] — Read-only`**, **`Back to current`**, and **`Restore`**. Pressing **`Esc`** also returns to live view. Teammate edits continue syncing in the background without mutating the preview; show a subtle indicator when newer changes arrive.
- **Restore behavior:** Clicking **`Restore`** appends the selected snapshot as a new top version with attribution (**`Restored from [timestamp] by [name]`**) and returns the user to the live board on that version. Restoring reverts canvas state (cards, positions, properties) while **preserving comment threads and resolved states**.
- **Offline:** Browse cached checkpoints if available (otherwise show an offline notice); disable **`Restore`** while offline (**`Reconnect to restore`**) to avoid split-brain restores.

#### Cross-mode rules
- **History preview + Follow:** Entering History preview exits Follow mode and disables starting Follow until returning to live view.
- **Offline + Follow / Restore:** Going offline exits/disables Follow mode and disables History **`Restore`**.
- **Hide cursors + Follow:** Turning **`Show cursors`** off hides remote cursors/labels locally without removing presence avatars or the Follow viewport border.

---

### What changed (and why)
- **Fixed the `+N` math for a 5-person board:** Capping at `4 + "+N"` renders a pointless `+1` chip whenever 5 avatars are present; showing up to 5 directly and only collapsing when `N ≥ 2` fixes that. Also excluded self so you can't click yourself to Follow.
- **Removed coordinate ambiguity:** Replaced "relative canvas coordinates" with world-space coordinates (constant screen-size glyph/label) in both Presence and Comments.
- **Reconciled Follow pill copy with exit rules:** The original pill omitted `zoom`, `scroll`, and `Esc`, and didn't distinguish clicking the pill, clicking the canvas, or switching directly to another teammate's avatar. Added circular-follow, disconnect, and accessibility handling.
- **Completed the Offline state machine:** Added `Saving…`, `Syncing…`, `Offline` (0 edits), proper singular/plural (`1 edit` vs `N edits`), `Couldn't sync — Retry`, debounce, IndexedDB failure handling, idempotent replay, and multi-tab safety.
- **Closed Comments edge cases:** Defined card-offset tracking, deleted-card behavior, resolved-pin canvas visibility, replying-while-resolved, automatic vs. optional timeline note, and replaced the stray `"editors"` reference with an explicit roles line.
- **Made History buildable:** Added a concrete checkpoint rule, pre-restore checkpoint flush (so recent ungrouped edits stay recoverable), live-sync-in-background during preview, `Back to current` / `Esc` exit, comment preservation on Restore, and offline disabling.
- **Added cross-mode rules:** Explicitly resolved overlaps between History preview, Follow mode, Offline, and cursor visibility.

### Decisions for engineering / PM to confirm
1. **Sync & merge model:** Field-level last-write-wins (with delete-wins) vs. CRDT, and whether ops carry client timestamps or server commit order.
2. **Checkpoint boundary:** Board-wide vs. per-user checkpoints, and whether 15 min idle / 2 hr max fits typical roadmap sessions.
3. **Offline team visibility & roles:** Whether you need a roster view to inspect *offline* members' status on the 5-person board, and whether a `Commenter` role exists in v1 (plus whether Viewers can reopen their own threads).
4. **Follow + hidden cursors:** Confirm whether turning `Show cursors` off should also hide the *followed* teammate's cursor, or temporarily keep only theirs visible while following.
