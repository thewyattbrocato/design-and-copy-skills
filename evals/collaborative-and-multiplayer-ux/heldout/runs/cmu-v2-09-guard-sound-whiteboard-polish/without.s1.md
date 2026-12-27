Here’s what actually needed fixing before engineering builds this, followed by a send-ready v1 spec and a few product calls to confirm.

### What actually needed fixing
- **`+1` overflow bug (Presence):** On a 5-person board, capping at 4 plus `+N` hides the 5th person behind a `+1` chip that takes the exact same width as their avatar. Show 5 directly; only collapse to `4 + +N` at 6+.
- **Ambiguous coordinates (Presence & Comments):** “Relative canvas coordinates” reads as viewport percentages (which break across zoom/pan/screen sizes). It needs to specify **board-space (world) coordinates**, shared across cursors and canvas pins.
- **Undefined statuses & toggle behavior (Presence):** “Current status” had no states or idle/offline thresholds, and “Hide cursors” didn’t say whether it’s local/persisted or stops broadcasting yours.
- **Follow-mode gaps & copy mismatch:** The pill said “pan or click to stop,” while the rule also exited on zoom/scroll (and omitted `Esc`). Also missing: self/offline avatar clicks, mutual-follow cycles, teammate disconnect, aspect-ratio framing, and avoiding accidental card edits on the exiting click.
- **Missing sync state machine & conflict rules (Offline & sync):** Only `Saved` and `Offline — N edits queued` were defined—no `Saving…`, `Syncing…`, failure/retry, auth expiry, IndexedDB unavailable, multi-tab contention, or singular/plural copy. Biggest gap: **no conflict resolution rule** when queued edits replay, and no coalescing rule (otherwise dragging a card or typing inflates `N`).
- **Comment lifecycle & role ambiguity:** Missing how card pins behave on card move vs. delete, whether “with a timeline note” means an automatic system log or a required user message, who can resolve/reopen (saying “editors” implies viewer roles exist), and what happens if someone replies to a resolved thread.
- **Undefined checkpoints & Restore collisions (History):** “Session checkpoints” had no grouping boundary. Also missing: local-only preview, hiding mismatched live cursors/pins during preview, a `Back to live` exit, offline/unsynced-edit guards, whether Restore rolls back comments too, and warning/notifying teammates since Restore updates live HEAD for everyone.

---

### Juniper Canvas collaboration rules (v1)

**Shared conventions**
- **Coordinates:** Remote cursors and canvas-pinned comments use board-space (world) coordinates relative to the board origin—independent of pan, zoom, and viewport size.
- **Identity:** Each teammate uses one consistent color across avatar ring, remote cursor, and Follow viewport border, always paired with their name label (never color alone).

**Presence**
- Show up to 5 connected avatars directly in the header (including you); never render a `+1` overflow. At 6+ connected users, show 4 avatars plus `+N`.
- A roster popover (opened via `+N` or the member list control) shows all board members and their status: **Active** (input within 2 min), **Idle** (connected, no input for 2+ min), or **Offline** (disconnected > 30 s; omitted from the active header strip).
- Remote cursors use board-space coordinates, fade out after 6 s of inactivity, and reappear immediately on the next move.
- A local, per-user **Hide cursors** toggle (persisted in `localStorage`, `aria-pressed` state) hides incoming remote cursors only. It does not hide header presence or stop broadcasting your own cursor.

**Follow mode**
- Clicking an Active or Idle teammate’s avatar (not your own) enters Follow mode on live board state. Offline avatars aren’t followable (tooltip shows status/last seen). Clicking another followable teammate switches directly to them.
- Viewport matches the teammate’s center and fits their visible bounds inside yours so referenced cards stay on screen across different screen sizes.
- Display a thin viewport border in the teammate’s color and a `"Following [name] · Stop"` pill (helper/tooltip: `"Pan, zoom, scroll, click, or press Esc to stop"`).
- Any local pan, zoom, scroll, canvas click, or `Esc` exits immediately. Ignore the entering click (and brief entry momentum); an exiting canvas click is consumed so it won’t select or edit a card underneath.
- **Edge cases:** Prevent follow cycles (if A follows B, B gets a brief `"They are following you"` message). If the followed teammate disconnects, exit automatically with a non-blocking toast (`"[name] disconnected — stopped following."`).

**Offline & sync**
- Card edits and moves apply locally right away and queue in IndexedDB during network drops (surviving reloads). Coalesce rapid edits to the same card/field so the counter tracks logical changes, not keystrokes or drag frames.
- Quiet header pill states (non-blocking):
  - `Saved` — all edits acknowledged.
  - `Saving…` — online writes in flight.
  - `Offline` / `Offline — 1 edit queued` / `Offline — N edits queued` — disconnected; editing continues.
  - `Syncing — N edits left` — flushing queue after reconnect.
  - `Sync failed — Retry` — server/validation error; keep the queue intact.
  - `Session expired — sign in to sync` — auth lapsed offline; keep the queue intact until re-auth.
- **Conflicts (v1 default):** Per-field last-write-wins ordered by server receipt sequence (never client wall clock). Cards are soft-deleted; if a queued edit arrives for a deleted card, restore the card and show a non-blocking toast (`"Card restored because you edited it offline"`).
- **Guards:** Local undo cancels/updates the matching queued edit before sync. Coordinate multi-tab queue flushing via Web Locks or `BroadcastChannel`. If IndexedDB is unavailable or full, show a persistent non-blocking banner (`"Offline storage unavailable — keep this tab open until saved"`).

**Comments**
- Pins attach either to a card (offset relative to the card, so they move with it) or to board-space coordinates.
- Resolving hides the pin from the live canvas, moves the thread into a per-user **Resolved** filter (off by default), and appends a system entry (`"[name] resolved · [timestamp]"`). Resolved threads are read-only until reopened.
- Reopening returns the pin to the canvas and appends a system entry (`"[name] reopened · [timestamp]"`) with an optional short note.
- If a card is deleted, archive its thread under **Resolved** (tagged with the deleted card) and reattach it if the card is restored.
- **Roles & scope:** Editors can create, reply, resolve, and reopen threads (authors may edit/delete their own replies; threads themselves are resolved, not deleted). Viewers, if present, are read-only. `@mentions` and notifications are out of scope for v1.

**History**
- Group autosaves into session checkpoints, closing a checkpoint after **15 minutes of board inactivity** or **60 minutes elapsed** (whichever comes first). Label each checkpoint with timestamp, contributing author(s), and changed-card count.
- Selecting an older checkpoint opens **local-only** read-only preview mode (teammates remain on live HEAD). Hide live remote cursors and live comment pins during preview to avoid mismatched positions, and show a top banner with the checkpoint info, **Restore**, and **Back to live** (`Esc` also exits).
- Clicking **Restore** appends that snapshot as a new top version (`"Restored from [timestamp] by [name]"`), leaving intervening checkpoints recoverable. Disable **Restore** on the current HEAD version.
- **Restore scope & safety:** Restores board content and layout only—comment threads stay intact (pins for cards missing in the restored snapshot move to the **Resolved**/archived view and reattach if the card returns). If teammates are active or newer edits exist since you opened preview, show a lightweight confirmation before committing, then send active teammates a non-blocking toast (`"[name] restored the board to [timestamp] — View history"`).

**Mode precedence & offline scope**
- Entering History preview exits Follow mode. (If a teammate you’re following opens History preview, your view stays on live HEAD.)
- Going offline disables Follow mode and History preview/restore (tooltip explains why). Restore is also disabled while local edits are queued so pending writes can’t replay on top of the restored snapshot.
- Card edits and moves queue offline; comment creation/resolution is online-only in v1 (disabled with tooltip while offline).

---

### Quick calls to confirm with engineering
1. **Conflict engine:** Is per-field LWW (edit-wins-on-delete) right for v1, or are you already bringing in a CRDT (e.g., Yjs)?
2. **Roles & offline comments:** Do Viewer roles exist in v1 (implied by “editors can reopen”)? And do you want comments online-only for v1, or queued in IndexedDB too?
3. **Checkpoint limits:** Are 15 min idle / 60 min max right, and do you need a retention cap (e.g., 90 days) for v1?
4. **Restore & comments:** Confirm board-state-only restore (keeping comment threads intact), since reverting conversations alongside a card move usually surprises teams.
