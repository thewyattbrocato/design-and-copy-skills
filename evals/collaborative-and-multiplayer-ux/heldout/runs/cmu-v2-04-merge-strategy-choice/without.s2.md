**No — do not use character-by-character CRDT auto-merge on all three screens.**

Keep the **real-time transport layer** uniform (one WebSocket/sync pipeline, auth, presence heartbeat, offline queue, reconnect handling, and audit log), **not the merge semantics**. A text CRDT solves parallel prose editing; applying it to structured safety numbers or status transitions creates silent data corruption and breaks operational accountability.

---

### At a Glance

| Screen | Right concurrency model | Why text CRDT fits / breaks | Presence & sync UX |
| :--- | :--- | :--- | :--- |
| **1. Crew debrief memo** | **Text CRDT** (ideally inside per-entry blocks, not one giant blob) | **Fits.** Parallel prose edits rarely conflict semantically; blocking or last-write-wins loses notes. | Live named cursors/carets, avatar stack (`3 editing`), subtle typing indicator per flight entry, quiet `Saved / Syncing / Offline` state. |
| **2. Weight & fuel balance sheet** | **Optimistic concurrency control (OCC)** with atomic revision commits, server-side recalculation, and coupled sign-off invalidation | **Dangerous.** Character merging can splice `4800` + `5200` into `45200` or `4820`. Even field-level auto-merge can preserve `Signed Off` on newly changed cargo/fuel numbers. | **No live cursors or keystroke streaming.** Role-tagged viewer/editor banner, soft field badges (`Alex editing…`), explicit `Save Revision` / `Sign Off`, diff banner on conflicts, revision-bound sign-off badge. |
| **3. Gate turnaround board** | **Command-based state machine** (explicit target states, idempotency keys, server ordering, precondition checks) | **Wrong abstraction.** Merging strings yields garbage (`FuelingReady`). Even naive client-clock LWW regresses `Complete` back to `In Progress` when a ramp tablet reconnects. | **Glanceable, zero-cursor UI.** Last-updated stamp on each card (`T. Reyes · 2m ago`), `Pending sync` ring on unACKed taps, brief highlight on remote updates, undo toast, top stale/offline banner. |

---

### 1. Crew Debrief Memo
* **Use a text CRDT, with structure.** Auto-merging narrative notes from 3–5 coordinators is the right use case. Structure the memo as **timestamped, author-attributed entries** (e.g., grouped by flight or topic) with CRDT editing inside each entry—this avoids two coordinators interleaving sentences in the same paragraph and keeps authorship intact.
* **Audit & handoff rule:** Once a shift or debrief closes, lock entries to **append-only addenda** (`Correction by M. Patel · 14:22Z`) rather than allowing silent retroactive rewrites.
* **Presence UX:**
  * Live colored carets with coordinator name/initials (at 3–5 users this adds clarity without clutter).
  * Small header avatar stack showing active viewers/editors.
  * Quiet per-entry indicator (`Maya is adding a note to NS-412…`) so two coordinators do not duplicate the same incident report.
  * Unobtrusive `Saved` / `Syncing` / `Offline — queued locally` indicator; after reconnect, briefly note that offline edits merged in. No conflict modals.

### 2. Weight and Fuel Balance Sheet
* **Never auto-merge characters or silently merge coupled fields.** Two distinct failure modes make this unacceptable:
  1. **Character splicing:** Concurrent edits to `4200` (`→ 4800` and `→ 5200`) can merge into a plausible-looking number neither person entered (`45200`, `4820`, `5800`).
  2. **Invariant & sign-off drift:** `Passenger count`, `cargo weight`, `fuel load`, derived CG/MTOW calculations, and `sign-off status` are coupled. If a dispatcher changes cargo weight while the captain signs off, auto-merging leaves `Signed Off` attached to unreviewed numbers (or combines values that exceed balance limits).
* **Concurrency model:**
  * Keep edits in a **local draft** until submitted (do not broadcast half-typed digits like `4` → `42` → `420` → `4200`).
  * Submit **atomic revisions** checked against `base_version` (OCC / ETag). On commit, recalculate derived weight/balance checks server-side and append an immutable audit record.
  * **On conflict (`409`):** Never overwrite silently. Keep the user's draft intact and show an **inline diff** of the newly committed revision versus their proposed edits, with recalculated totals required before saving.
  * **Bind sign-off to a `revision_id` / content hash:** Any committed change to passengers, cargo, or fuel **automatically invalidates `Signed Off`** back to `Draft / Needs Re-sign-off` (or triggers a formal Amendment) and notifies the previous signer.
  * **Offline rule:** Allow read-only viewing and optional local drafting, but **block sign-off and automatic submit on reconnect** until validated against the latest server revision.
* **Presence UX:**
  * Skip live cursors. Show a clear header bar distinguishing viewers from active editors with roles (`Viewing: Capt. Lee · Editing: J. Ortiz (Fuel load)`).
  * Add a **soft lock / advisory badge** on fields currently being edited (`J. Ortiz is editing…`) to avoid duplicated work without permanently stranding the sheet if someone walks away or drops signal.
  * If another revision lands while someone is drafting, show a non-destructive banner: `Updated to Rev 4 by M. Patel — Review changes`.
  * Display sign-off freshness explicitly (`Signed off for Rev 3 — STALE after Rev 4 cargo update`).
  * Use explicit `Save Revision` and `Sign Off` actions rather than ambiguous autosave.

### 3. Gate Turnaround Board
* **Use per-card state transitions, not text CRDT or toggles.** Independent cards (`Fueling`, `Catering`, `Cabin Check`) should update independently without blocking one another, so cross-card concurrency is easy. The real risks are **same-card races, offline ramp devices, and the `Ready` milestone**.
* **Concurrency model:**
  * Send **explicit target-state commands** (`setState("Complete")`), never blind toggles (`toggleComplete()`), which cancel each other out when two leads tap concurrently. Include a client-generated `event_id` for idempotent retries and `expected_state` for conflict detection.
  * Order transitions using **server receipt/sequence rules**, not device wall-clock timestamps (ramp tablets drift and reconnect late from dead zones).
  * Treat **duplicate forward taps** (`In Progress` + `In Progress`, or `Complete` + `Complete`) as harmless no-ops.
  * Apply **safety-first / exception precedence** on conflicts: if a tablet reconnects with a stale `In Progress` after another lead already recorded `Complete`, reject it rather than regressing the card; if one lead marks `Issue/Hold` while another marks `Ready`, **`Issue/Hold` wins** (and **automatically demotes `Ready`** to `Blocked / Attention Needed` unless a supervisor explicitly overrides with a reason).
* **Presence UX:**
  * Optimize for **gloves, outdoor glare, and quick glances**—no per-card avatars, cursors, or routine "Are you sure?" modals.
  * Put attribution right on each card: `Complete · T. Reyes · 14:14Z`.
  * Show a distinct **`Pending sync` ring/state** on taps not yet acknowledged by the server—never look confirmed green while offline.
  * On remote change, flash a subtle 1–2s highlight (plus optional chime/haptic for `Hold/Issue` or `Ready` rollback, respecting reduced-motion settings).
  * Provide a **brief Undo toast** for routine taps (emitting a new explicit transition). Reserve confirmation dialogs for clearing a `Hold/Issue` or overriding a `Ready` precondition.
  * Surface a compact `Live` vs. `Reconnecting · data from 14:16Z` status bar at the top, and notify lightly if a queued offline tap was superseded on reconnect (`Fueling already marked Complete by T. Reyes at 14:14Z — your update wasn't applied`).

---

### How to Keep the Backend Uniform Anyway
Tell engineering to share **one sync envelope**, backed by a **per-screen merge handler**:

```text
Shared layer: WebSocket pub/sub · Auth & roles · Presence heartbeats ·
              Offline queue & retry · Immutable audit log · UTC server timestamps

Per-screen strategy:
  ├── Debrief memo     → CRDT text merge (per entry) + shift-close lock
  ├── Balance sheet    → Atomic OCC revision commit + server calc + sign-off hash
  └── Turnaround board → Idempotent state-transition commands + precondition gate
```

That keeps infrastructure, monitoring, auth, and reconnect plumbing consistent without risking corrupted load sheets or misleading gate states.
