**No — don’t use live character-by-character CRDT auto-merge on all three screens.**

Uniformity belongs in the **transport, offline queue, and presence plumbing**, not the merge rule. Character-level CRDT only fits free-text prose. On a safety-critical weight and fuel balance sheet, broadcasting half-typed digits (for example `"12"` on the way to `"120"` passengers or `"15"` on the way to `"1500"` fuel) risks someone acting on an unfinished value, and auto-merging two edits inside the same numeric field can produce a number neither coordinator typed (like splicing `120` and `145` into `1245`) or leave a stale sign-off attached to changed weights. On the gate turnaround board, cards are discrete state toggles, so character-level CRDT adds complexity with no payoff.

### Quick comparison

| Screen | Concurrency model | Presence UX | Undo & conflict handling |
| --- | --- | --- | --- |
| **1. Crew debrief memo** | Character- or block-level CRDT/OT auto-merge | Capped avatars (3–5 + `+N`), calm carets with gutter/header tags, **Hide cursors** toggle | Local-only `Undo`; grouped session history with non-destructive restore |
| **2. Weight & fuel balance sheet** | Local draft until commit + auto-expiring soft field/row locks (no live keystroke streaming) | Capped avatars + thin active-field outline & `"Editing..."` initials badge (no live values or overlapping pills) | Explicit field-level conflict review (**Keep mine / Accept theirs / Merge**); edits invalidate sign-off |
| **3. Gate turnaround board** | Optimistic atomic state updates with version check | No cursors; optional compact gate presence + per-card recent-author & timestamp stamp | Local revert for own accidental tap; lightweight collision cue on near-simultaneous conflicting flips |

---

### 1. Crew debrief memo (free-text daily operations log)
CRDT/OT works well here because 3–5 coordinators writing notes in separate lines rarely violate hard invariants, and locking the log would stall post-flight handoffs.

- **Concurrency:** Stream live character- or block-level auto-merges with zero blocking locks. Scope `Cmd+Z` / `Ctrl+Z` strictly to the local coordinator’s own recent edits so nobody quietly undoes a teammate’s entry.
- **Presence:** Show a capped header avatar stack (starting point: 3–5 visible avatars, active editors first, plus a `+N` overflow list showing each person’s status and active section). Reuse one restrained accent color per person across avatar ring, caret, and light tinted selection—always paired with initials or a name label.
- **Cursor restraint:** Use artifact-anchored carets (not floating pointer arrows), place name tags in the left gutter, block header, or a cleared gap above the paragraph so they never cover adjacent prose, and fade idle pills then carets after roughly 5–10 seconds. Add a local **Hide cursors** toggle. If leads run live debrief walkthroughs, make **Follow / Spotlight** opt-in with an active banner and instant breakaway on any scroll, click, or `Esc`.
- **History:** Collapse autosaves into readable session checkpoints/milestones (author, time, short diff) rather than raw keystroke logs. Preview old snapshots read-only, and make **Restore** append a new top version so intervening notes remain auditable and reversible.

### 2. Weight and fuel balance sheet (structured, safety-critical form)
Never stream live keystrokes or silently auto-merge fields on this screen.

- **Concurrency:** Keep typed inputs **local until committed**. While online, pair active focus with soft field/row locks (or `"Editing..."` attribution) that **auto-expire** after brief inactivity or disconnect—plus an explicit supervisor override/take-over path—so a closed tablet never strands a flight sheet.
- **Conflict review (no silent LWW):** When offline or concurrent edits collide on the same field, preserve both versions visibly with author names, timestamps, and highlighted field differences. Offer unambiguous actions: **Keep my version**, **Accept [Name]’s version**, or **Edit combined result**. Scope review strictly to colliding fields so unrelated fields sync cleanly.
- **Sign-off invariant:** Treat `sign-off status` as coupled to passenger count, cargo weight, and fuel load. Any edit to those fields after sign-off—or any concurrent edit colliding with a sign-off commit—should explicitly flag or clear the sign-off for re-verification rather than blending a stale approval onto updated numbers. Keep changes and conflict resolutions in an append-only audit trail.
- **Presence:** Keep header avatars capped and separate live viewers from who holds edit/sign-off permission. Inside the form, **do not** float cursors or name pills over numeric values: highlight the active field/row with a subtle colored outline and a non-overlapping label-row or corner badge (e.g., `MR editing…`) showing *who* is editing, never their half-typed digits.

### 3. Gate turnaround board (quick status cards)
Ramp leads need fast, predictable taps—not collaborative text editing.

- **Concurrency:** Send optimistic, atomic whole-card state transitions (e.g., `Fueling: in_progress → complete` with a revision token) rather than text diffs. Stamp each card with recent-author attribution and time (`Ready · Sam, 14:22`) so leads immediately see why a status changed.
- **Collisions:** If two ramp leads flip the same card nearly simultaneously (or after an offline queue drains), surface a lightweight, non-blocking collision cue on that card showing the competing change and a quick confirm/revert option—never silently discard a conflicting flip, especially if `Ready` is toggled back off. Keep `Undo` scoped to the lead’s own last tap.
- **Presence:** Skip live cursors, floating pointers, and follow mode. Use per-card author/timestamp attribution plus a minimal capped header indicator (or active count) if dispatchers want to see who is active on that gate. Avoid reordering or shifting cards underneath a lead’s thumb when remote updates arrive; use a brief subtle border highlight instead.

---

### Shared guardrails across all three screens
- **Separate ephemeral state from durable content:** Keep carets, `"Editing..."` locks, and viewport state out of the durable mutation log and version history.
- **Offline-first sync (important for ramps/gates):** Never block reading or local drafting with a `"Connection lost"` modal. Persist local edits immediately, display one quiet ambient sync pill (`Saved`, `Saving...`, `Offline, pending edits queued`, `Sync conflict (1)`), and warn on tab close **only** while unsynced edits remain. On reconnect, visibly drain the queue (`Syncing N queued changes...` → `All changes synced`) and route only true collisions to review. On the balance sheet, keep unsubmitted/offline drafts unmistakably distinct from committed or signed-off records.
- **Upfront roles & calm accessibility:** Disable/hide edit controls upfront for read-only roles (with a reason tooltip and request-access path) instead of throwing errors on save. Never stream remote cursors, keystrokes, or rapid card flips into `aria-live="assertive"`, never steal focus on incoming patches, and use polite announcements only for sparse events (like a new conflict or sign-off invalidation).

**Engineering path:** Build one shared sync engine (auth, offline queue, reconnect state, ephemeral presence channel, audit log) and swap the **merge/commit adapter per screen**: CRDT/OT for the debrief memo, revision-checked commit + soft lock + conflict diff for the balance sheet, and atomic transition with lightweight collision flag for the turnaround board.
