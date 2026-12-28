**No—do not use live character-by-character CRDT auto-merge on all three screens.**

Engineering *can* keep the underlying transport, offline queue, and presence plumbing uniform, while separating ephemeral presence from durable content. What must differ per screen is **when edits broadcast** and **how conflicts resolve**, because merging character streams inside a safety-critical form or a discrete status board breaks safety invariants and trust.

Specifically, on the **weight and fuel balance sheet**:
- Streaming half-typed values lets another coordinator read and act on an incomplete number (e.g., `"12"` on the way to `"120"` passengers or `"40"` on the way to `"4000"` fuel).
- Character-level auto-merge can combine two independent edits into a value neither person entered (e.g., `120` + `140` merging into `1240` or `1402`).

---

### Recommended model per screen

| Screen | Concurrency & merge model | Presence UX |
| --- | --- | --- |
| **1. Crew debrief memo** (free-text ops log) | Character- or block-level CRDT/OT auto-merge | Capped avatar stack, non-overlapping gutter/block-header badges, fading carets, local **Hide cursors** toggle |
| **2. Weight & fuel balance sheet** (safety-critical form) | Commit-on-save/blur (no live keystroke broadcast), auto-expiring soft field locks, explicit field-level conflict review | Capped avatar stack, static field outline + `"Editing..."` badge clear of input values; no live cursors or pointers |
| **3. Gate turnaround board** (status cards) | Optimistic atomic per-card state updates with recent-author attribution; lightweight collision notice only on near-simultaneous flips | Ultra-light header avatars (optional) + recent-author/timestamp on each card; no live cursors or typing indicators |

---

### 1. Crew debrief memo
- **Concurrency:** This is the one screen where live character- or block-level CRDT auto-merge fits well. Coordinators writing separate notes rarely violate invariants, and hard locks disrupt debrief flow. Scope `Undo` (`Cmd+Z` / `Ctrl+Z`) strictly to the local user's own recent edits so one coordinator never reverses another's note.
- **Presence:**
  - Cap visible header avatars at roughly **3 to 5** (starting point) sorted by activity, with a `+N` overflow menu listing everyone's status (`Editing`, `Viewing`, `Idle`) and section. Keep live presence separate from durable Share/Access permissions.
  - Reuse one restrained accent color per coordinator across their avatar ring, caret, and light tinted selection—paired with initials or a name label (never color alone).
  - Anchor carets to document/block offsets (not window coordinates). Fade idle carets after roughly **5 to 10 seconds** (name pill first, then caret).
  - Put active-editor name tags in the left gutter, a block header, or a cleared gap above the block—never floating over adjacent prose. Skip free-floating pointer arrows.
  - Include a local **Hide cursors** (focus) toggle. If you add **Follow** mode at all, make it opt-in with an active banner and instant breakaway on any scroll, click, or `Esc`.

### 2. Weight and fuel balance sheet
- **Concurrency:**
  - **Hold edits local while typing.** Do not broadcast partial numbers or statuses until explicit save/commit (or validated blur).
  - **Use auto-expiring soft field/row locks** while online: release automatically after brief inactivity or disconnect, with an explicit override/take-over path for authorized leads so a closed laptop never strands a flight sheet.
  - **Never use silent last-write-wins or blind partial mixing.** Couple sign-off status to the underlying values so changing passenger count, cargo weight, or fuel load cannot coexist silently with an old sign-off—flag or reset sign-off for re-verification.
  - **Resolve collisions explicitly.** When offline or concurrent edits collide on reconnect/save, sync non-colliding fields normally and open field-level conflict review only for colliding fields. Show both values side by side with author names, timestamps, and highlighted differences, paired with unambiguous actions: **Keep my version**, **Accept [Name]'s version**, or **Edit combined result**.
  - Scope `Undo` to the local user's own uncommitted/recent edits.
- **Presence:**
  - Capped header avatar stack (`3 to 5` + `+N` overflow showing role/status).
  - **No live cursors, keystroke streaming, or floating arrows.** Show a thin colored outline on the active field plus a compact, non-overlapping `"Editing..."` badge (with name/initials) in the field label row or margin so numeric values stay fully legible.
  - Degrade unauthorized roles upfront: render disabled/read-only controls with a reason tooltip and **Request edit access** action instead of letting someone click Sign Off or edit and fail on save.

### 3. Gate turnaround board
- **Concurrency:**
  - Text CRDTs solve the wrong problem here. Use **fast optimistic updates** backed by atomic per-card status writes (not character merges).
  - Add a **lightweight collision cue** on the card only when two ramp leads flip the same card nearly simultaneously or a queued offline tap conflicts with a newer server state—especially important if a stale offline toggle would regress `Ready` back to an earlier stage. Avoid blocking conflict modals for routine sequential taps.
  - Keep `Undo` local-only so a lead tapping undo reverses only their own recent flip.
- **Presence:**
  - Keep it minimal for fast scanning on phones/tablets: compact header avatars (optional) plus **recent-author + timestamp attribution** on each card (e.g., `Ready · Maya · 14:12`).
  - No live cursors, typing indicators, or floating arrows. When a remote update lands, apply a brief subtle highlight without stealing focus or covering the card label.

---

### What engineering *should* keep uniform across all three screens
1. **Separate ephemeral presence from durable data** on the shared realtime channel, and keep one transport/auth layer underneath while swapping per-screen merge strategies (CRDT for prose, versioned compare-and-swap + soft lock + conflict record for the balance sheet, atomic state mutation for board cards).
2. **Local-first offline queueing and quiet sync state:** Never block reading or drafting with a `"Connection lost"` modal—crucial for ramp Wi-Fi. Persist local edits immediately and show one ambient sync pill (`Saved`, `Saving...`, `Offline, pending edits queued`, `Sync conflict`). Drain visibly on reconnect (`Syncing N queued changes...` → `All changes synced`) and warn on tab close **only** while unsynced local edits remain.
3. **Non-destructive version history:** Group autosaves into readable session checkpoints/milestones with attributable diffs (not color alone). Preview older states read-only with a persistent banner, and **Restore** by appending a **new top version** so dispatch logs, balance sheets, and sign-off histories stay auditable and reversible.
4. **Calm accessibility:** Never stream remote carets, keystrokes, or rapid card flips into `aria-live="assertive"`, and never steal focus on incoming patches. Reserve polite announcements for sparse state changes and provide an on-demand collaborators list.
