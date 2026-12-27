**No.** Do not use live character-by-character CRDT auto-merge across all three screens.

A text CRDT guarantees **convergence** (every client ends up seeing the same string), not **correctness**, **cross-field validity**, or **human safety**. Using it on numbers, sign-offs, and discrete statuses trades a short-term backend shortcut for silent data corruption—the worst possible failure mode in flight dispatch.

You can still give Engineering a uniform backend by sharing the **realtime plumbing** (WebSocket rooms, presence heartbeats, connectivity state, RBAC, and audit log) while letting each screen use the **merge policy that matches its data model**.

---

### Side-by-side summary

| Screen | Char-level CRDT? | Recommended concurrency model | Offline policy | Presence UX |
| :--- | :--- | :--- | :--- | :--- |
| **1. Crew debrief memo** | **Yes** *(or append-only entries)* | Sequence CRDT inside a shared draft—or per-entry append-only log with edit/amend attribution | Safe to queue & auto-merge on reconnect | Active roster, named live cursors/selections, section highlight |
| **2. Weight & fuel balance sheet** | **No** *(unsafe)* | Whole-record optimistic concurrency (CAS/`expectedVersion`) + immutable signed snapshots + optional advisory edit lock | Read-only or unsubmitted local draft; never auto-merge | Roster + role, field-level "editing" chip (no cursors), conflict diff banner |
| **3. Gate turnaround board** | **No** *(wrong model)* | Idempotent, server-validated state-machine commands (`set` target state, never `toggle`) | Queue intent commands with `idempotencyKey`; label `Pending sync` | Light board count/roster, per-card actor + timestamp, update pulse (no cursors) |

---

### 1. Crew debrief memo (free-text daily ops log)

**Why CRDT works here—with one caveat:**
Free text is the one screen where character-level CRDT auto-merge genuinely fits. The caveat is **accountability**: if post-flight notes act as an operational or compliance record, coordinators shouldn't be able to silently overwrite or erase each other's statements in one undifferentiated document.
- If it's a **collaborative shift scratchpad**: a text CRDT (e.g., Yjs/Automerge) is the right fit, backed by timestamped revision snapshots.
- If it's a **formal post-flight log**: model each note as an **attributed, append-only entry** (so Coordinator B adds an amendment rather than mutating Coordinator A's words), and restrict CRDT co-editing to inside a single draft entry or shift summary block.

**Concurrency & offline behavior:**
- Live CRDT sync while online; local queue with automatic merge on reconnect.
- Use **server timestamps** for entry order/shift cutoff so late offline edits from yesterday's flight don't silently disappear into the wrong day's debrief.

**Presence & UX:**
- **Header roster:** Named avatars/initials (e.g., *Maya, Dev, Luis*—with only 3–5 coordinators, names beat anonymous dots).
- **In-document presence:** Colored carets, selection highlights, and short-lived name flags that fade after a few seconds of idle time so 5 cursors don't obscure prose.
- **Sync & history:** Quiet status indicator (`Synced` / `Syncing…` / `Offline — queued`), plus a **version/author attribution** view showing who added or changed what.
- **Reconnect cue:** Briefly highlight newly merged passages with an attribution marker (`New from Dev`) so coordinators don't miss a post-flight safety note that merged silently while they were offline.

---

### 2. Weight and fuel balance sheet (structured form + sign-off)

**Why CRDT fails dangerously here:**
1. **Digit interleaving:** If fuel load starts at `12000` and two users concurrently edit it to `14500` and `13000`, character-level merge can produce `143500` or `14300`—valid digits, wrong fuel load.
2. **Broken cross-field invariants:** Even switching to a *field-level* Last-Write-Wins CRDT fails. Dispatcher A updates cargo weight **and** recalculates fuel load; Dispatcher B updates passenger count **and** taps **Sign off**. Auto-merge produces a combination **no human ever verified**, with a valid signature attached to unreviewed numbers.

**Concurrency & offline behavior:**
- **Whole-aggregate Optimistic Concurrency Control (CAS):** Every save and sign-off sends `expectedVersion` (or a hash of the exact input snapshot). If the sheet changed underneath the user, the server rejects the write with `409 Conflict` instead of merging silently.
- **Server-side recomputation:** Compute totals and CG/weight envelope checks atomically on the server from the committed inputs—never sync derived values independently.
- **Immutable signed snapshots:** Sign-off locks and binds transactionally to a specific revision (e.g., `Rev 3`). Any subsequent change requires an explicit **"Amend → Create Rev 4"** action that **invalidates or supersedes** `Rev 3`'s sign-off and notifies the original signer/crew.
- **Optional advisory edit lock:** A short, audited lease ("Jordan is editing — Lock expires in 5 min" with audited override) cuts down on wasted work during the final departure window, while server-side CAS remains the real safety guarantee.
- **Offline:** Fail closed. Allow read-only viewing (or an explicitly labeled local scratch draft), but **disable commit and sign-off** offline and never auto-push on reconnect.

**Presence & UX:**
- **No live cursors inside numeric inputs**, and **never live-swap values out from under someone's typing**.
- **Header presence with role tags:** e.g., *Jordan (Dispatcher) viewing · Sam (Load Planner) editing*.
- **Field-level focus indicator:** Subtle colored outline and compact name chip beside the field (*"Sam editing Cargo weight"*), keeping layout shift zero.
- **Explicit Save / Review / Sign-off controls** (not invisible autosave-as-you-type for flight-critical committed values). Display the **revision number, last editor, timestamp, and balance check state** directly next to the Sign-off button.
- **Conflict resolution diff:** On `409 Conflict` (or when remote updates land while local edits are dirty), keep the user's draft intact and show an inline diff: **Your value vs. Saved value (by whom, when)** with explicit actions: *Adopt latest*, *Apply my change*, or *Reload*.
- **Guard Sign-off:** Disable sign-off whenever the sheet has unsaved edits, failed envelope checks, or a newer server revision (*"Updated to Rev 4 by Sam — review changes before signing off"*).
- **Field-level audit trail:** Every change logged with actor, role, `old → new`, timestamp, and amendment reason.

---

### 3. Gate turnaround board (quick status cards)

**Why CRDT fails here:**
- Text-merging discrete states (`"Fueling"` + `"Ready"`) produces garbage.
- Even a per-card LWW register fails on the tarmac: a stale packet from a ramp lead leaving a Wi-Fi dead zone can silently **regress** a completed `Fueling` card back to `In Progress`, and a naive boolean `toggle` lets two simultaneous taps cancel each other out.

**Concurrency & offline behavior:**
- **Explicit, idempotent commands validated by a server-side state machine:** Send `{ action: "set_status", target: "complete", idempotencyKey, baseVersion }`—**never** `toggle`.
  - Two concurrent `Complete` taps succeed idempotently (no flip-back, no spurious error).
  - Legal transitions and invariants are enforced server-side (e.g., `Not Started → In Progress → Complete`, plus explicit `Hold/Issue` and `Reopen` with reason).
  - **`Ready` dependency rule:** The server blocks `Ready` until required prerequisites (`Fueling`, `Catering`, `Cabin Check`) are `Complete`. If any prerequisite is later reopened or flagged with an `Issue`, the server automatically flags/invalidates `Ready` and broadcasts the alert.
- **Server-authoritative timestamps** (ramp tablet clocks drift).
- **Offline:** Queue intent commands locally with an `idempotencyKey`. Never display an unconfirmed local tap as authoritative green `Ready`; mark it clearly as **`Pending sync`**. On reconnect, validate against current server state: apply if legal/idempotent, or surface a conflict if the card already moved forward or hit a `Hold`.

**Presence & UX:**
- **No cursors or typing indicators**—they add visual noise on glare-heavy tablets used one-handed or with gloves.
- **Lightweight board presence:** Compact chip (*"4 on Gate B12"*), expandable to see leads by role.
- **Per-card attribution & state:** Show status, actor/unit, and server timestamp right on the card (`Done · M. Chen · 14:21Z`, `In progress · Fuel 4`). Keep touch targets large with distinct visual states for `Confirmed` vs. `Pending sync` (e.g., amber dashed outline + sync icon) and a brief 1–2s pulse when another lead updates a card.
- **Explicit actions over toggles:** Primary progression button (`Start Fueling` → `Mark Complete`) with secondary `Flag Issue` / `Reopen`.
- **Non-blocking conflict handling:** For benign races (card already marked `Complete` by someone else seconds ago), snap to authoritative state and show a brief actionable toast (*"Cabin Check marked Complete by Rosa at 14:21Z — Flag Issue / Reopen?"*). Reserve modal confirmation for safety-relevant reversals (e.g., reopening after `Ready` or clearing a `Hold`).
- **Blocker preview on `Ready`:** If prerequisites are incomplete, show what's missing directly on the card (`Waiting on: Fueling, Cabin Check`) instead of a silent disabled button.

---

### How to keep Engineering's backend uniform (without forcing one merge rule)

Agree with Engineering's goal of avoiding three bespoke realtime stacks—just draw the abstraction boundary **one layer lower**:

- **Uniform (build once):**
  - WebSocket/SSE room gateway (scoped by shift / flight / gate turn)
  - Ephemeral presence channel (active users, role, current screen/field)
  - Connectivity / offline-outbox state and client sync-status bar
  - Append-only audit log schema (`actor`, `role`, `server_ts`, `entity_id`, `before`, `after`, `idempotency_key`)
  - Auth/RBAC middleware (e.g., who can sign off W&B, who can clear `Fueling` or `Ready`)
- **Per-screen strategy (plug in one small handler per model):**
  - Debrief memo → **CRDT doc** *(or append-only note entries)*
  - Balance sheet → **CAS transaction + immutable signed revision**
  - Turnaround board → **Idempotent state-machine command handler**

That gives you one realtime platform to operate and test, without sacrificing numeric integrity, valid sign-offs, or reliable gate readiness.
