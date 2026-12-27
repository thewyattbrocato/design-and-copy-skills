**No—do not use live character-by-character CRDT auto-merge on all three screens.**

Engineering can share the underlying transport, offline queue, and presence layer so the backend stays clean, but **merge rules and keystroke visibility must match each screen's data structure and error stakes**:

- **Crew debrief memo:** Character- or block-level CRDT auto-merge fits well.
- **Weight and fuel balance sheet:** Character-level CRDT auto-merge is unsafe—half-typed digits could be read and acted on before submission, blind character merges can corrupt numbers (for example, `120` → `140` plus `120` → `125` merging into `145` or `1240`), and editing passenger/cargo/fuel values could leave a stale `Signed off` status active.
- **Gate turnaround board:** Character-level CRDT is the wrong abstraction for discrete status cards (`Fueling`, `Catering`, `Cabin Check`, `Ready`). Atomic state updates with conflict detection fit better and stay simpler.

---

### Side-by-side summary

| Screen | Concurrency & merge model | Live typing broadcast? | Presence UX |
| --- | --- | --- | --- |
| **1. Crew debrief memo** | Character- or block-level CRDT auto-merge | Yes | Capped avatars, gutter/margin name tags, fading carets, focus toggle |
| **2. Weight & fuel balance sheet** | Local draft while typing + soft field locks (auto-expiring) + explicit field-level conflict review | **No** (commit on save/blur) | Capped avatars, non-overlapping `"Editing…"` field badges, no live pointers |
| **3. Gate turnaround board** | Optimistic atomic per-card updates + recent-author attribution + lightweight collision cue | N/A (atomic taps) | Compact viewer pill + card-level last-changed attribution, no live pointers |

---

### Screen-by-screen UX recommendations

#### 1. Crew debrief memo (free-text operations log)
*Edits in separate flight entries rarely violate invariants, and locks interrupt post-flight note-taking.*
- **Concurrency:** Use seamless character- or block-level CRDT auto-merge. Scope `Cmd+Z` / `Ctrl+Z` strictly to the local coordinator's own recent edits so nobody accidentally reverts a teammate's note.
- **Presence:**
  - Cap header avatars at roughly 3 to 5 (matching your coordinator count) with a `+N` overflow list showing each person's status (`Editing`, `Viewing`, `Idle`) and current section. Keep live presence separate from durable Share/Access permissions.
  - Assign one restrained accent color per coordinator and reuse it across their avatar ring, caret, and light tinted selection—always paired with initials or a short name label, not color alone.
  - Anchor name tags in the left gutter, block header, or cleared margin above a flight entry—never floating over adjacent lines of prose.
  - Position cursors in document coordinates, fade idle name pills and carets after roughly 5 to 10 seconds, and include a one-click **Hide cursors** focus toggle.
  - Keep **Follow** opt-in only (for example, during a live shift handoff), with a clear active banner and instant breakaway on any scroll, click, or `Esc`.

#### 2. Weight and fuel balance sheet (structured, safety-critical form)
*Incomplete numbers and silent overwrites carry operational and safety risk.*
- **Concurrency:**
  - **Hold edits local while typing.** Validate and commit values on save/submit (or explicit field confirm) instead of streaming partial keystrokes such as `12` on the way to `120` passengers.
  - **Use soft field or row locks with auto-expiry.** While someone is editing a field online, show `"Maya editing…"` and lock that field softly. Auto-release the lock on brief inactivity or disconnect, with an explicit override/takeover path so a closed tablet never strands a flight's balance sheet.
  - **Enforce the sign-off invariant.** Never silently keep `Signed off` valid after a weight, passenger, or fuel field changes (including via offline reconnect). Automatically downgrade/flag sign-off status for explicit review and re-sign-off.
  - **Surface explicit field-level conflict review** on offline/concurrent collisions—never silent last-write-wins or blind partial merging. Show both values side by side with author names, timestamps, and highlighted differences, offering concrete actions: **Keep my version**, **Accept [Name]'s version**, or **Edit combined result**. Scope review strictly to colliding fields so non-conflicting changes sync automatically, and log the resolution in version history.
- **Presence:**
  - Capped header avatar stack (`3–5` + `+N` overflow) separated from access permissions.
  - **No floating arrows or live text carets.** Use a thin accent border on the active field plus a compact corner/header badge (`Maya editing`) positioned clear of the numeric value so figures stay fully legible.

#### 3. Gate turnaround board (quick status cards)
*Speed and low friction matter, changes are atomic, and knowing who flipped a card prevents double-work.*
- **Concurrency:**
  - Use **fast optimistic atomic updates** per card (so taps respond instantly on ramp tablets, even over spotty apron Wi-Fi).
  - Stamp each card with **recent-author + timestamp attribution** (e.g., `Ready · J. Ortiz · 14:22`) so leads understand why a card changed.
  - Add a **lightweight collision cue** only when two leads flip the same card nearly simultaneously or when an offline queued tap collides with a newer server state—for example, an inline prompt letting the lead confirm **Keep Ready** vs. **Keep Catering** rather than silently clobbering the other person's tap. (If `Ready` depends on `Fueling`, `Catering`, and `Cabin Check`, either derive it or require explicit confirmation when prerequisites aren't complete.)
  - Scope Undo to the local user's own tap so undoing one tap never reverses another lead's status update.
- **Presence:**
  - A compact viewer count/avatar cap in the header and subtle remote-change highlight + initials on updated cards (paired with status text, not color alone). Omit live cursors/pointers—they add noise on tap-driven cards.

---

### How to keep the backend uniform safely
Standardize the **infrastructure envelope** across all three screens while parameterizing only the merge handler per record type:
1. **Separate ephemeral presence from durable content** on all three screens.
2. **One local-first offline queue and quiet sync pill** (`Saved`, `Saving...`, `Offline, pending edits queued`, `Sync conflict (1)`): never block reading or drafting with a `"Connection lost"` modal; warn on tab close **only** while unsynced local edits remain; visibly drain queued edits on reconnect (`Syncing N queued changes...` → `All changes synced`) and route only real collisions to conflict review.
3. **Grouped, non-destructive version history** (especially important for the ops memo and balance sheet): group rapid saves into readable session checkpoints with author attribution and non-color-only diffs; open past versions in a read-only preview banner first; **Restore** appends a new top version so intervening edits remain intact and auditable.
4. **Upfront role degradation:** hide or disable edit/sign-off controls for view-only users with a reason tooltip and **Request edit access** rather than failing after they type or tap, and preserve any unsynced local text if permissions change mid-session.
5. **Calm accessibility:** never stream remote cursors, keystrokes, or rapid card edits into `aria-live="assertive"`, never steal focus on incoming patches, reserve polite announcements for sparse state changes (conflicts, sign-off invalidation, reconnect summary), and offer an on-demand collaborators list.

*Assumptions:* All three screens are internal-only (Northstar dispatchers, coordinators, and ramp leads—not external/cross-tenant viewers), and the board's card changes can be undone cleanly as long as attribution and conflict cues catch simultaneous flips.
