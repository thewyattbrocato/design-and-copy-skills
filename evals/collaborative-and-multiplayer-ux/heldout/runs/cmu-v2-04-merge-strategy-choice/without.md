**No — don't use character-by-character CRDT auto-merge on all three screens.**

It fits the **crew debrief memo**, is **unsafe on the weight and fuel balance sheet**, and is the **wrong data model on the gate turnaround board**. You can still give engineering a uniform backend by sharing the **transport and platform plumbing** (real-time channel, auth, presence heartbeats, audit log, offline queue) while choosing **three different merge/validation rules** matched to each screen's risk and data shape.

---

### At a glance

| Screen | Char-by-char CRDT? | Recommended concurrency model | Save & offline model | Presence UX | Undo / recovery |
| --- | --- | --- | --- | --- | --- |
| **1. Crew debrief memo** | **Yes** (inside notes/body) | Text CRDT (ideally per attributed log entry) | Continuous autosave; offline edits queue & auto-merge | Active avatars, subtle colored carets, "typing" cue on active block | Per-user undo (`Cmd+Z`), soft-delete, revision history |
| **2. Weight & fuel balance sheet** | **No** (dangerous) | Server-authoritative OCC (`baseRevision` check) + atomic cross-field validation + immutable revisions | Explicit **draft → commit**; **block official commits & sign-off offline** | Viewers vs. draft editors; field-level `"editing"` badge (no live keystrokes); prominent `Rev` & sign-off banner | Undo inside local draft only; committed rollback creates a **new** revision and clears sign-off |
| **3. Gate turnaround board** | **No** (wrong granularity) | Idempotent explicit state commands (`set status`, `expectedState`) + precondition guard on `Ready` | Optimistic tap with distinct **`Pending sync`** look until server ack; safe queue on reconnect | Header active count + **actor & timestamp stamped on each card**; brief pulse on remote change | Instant Undo toast (5–8 s) for mis-taps; compensating event + gate activity log |

---

### 1. Crew debrief memo (free-text ops log)
**Why char-by-char CRDT fits:** Prose tolerates slight interleaving, coordinators work simultaneously across flaky airport Wi-Fi, and losing typed post-flight notes is the main risk.

**Design refinement:** Because this is a *daily operations log* (not a novel), wrap notes as **attributed entries** (author, timestamp, optional flight tag) and run the text CRDT inside each entry (or memo body). That keeps simultaneous typing smooth without blending two coordinators' sentences into one unattributed paragraph.

**Concurrency & presence UX:**
- **Autosave with honest sync states:** Distinguish `Saved` (server-acked) from `Offline — saved locally, pending sync`.
- **Ambient presence:** Compact avatar row in the header (`4 editing`), lightweight colored carets with names shown on hover or brief movement, and a subtle highlight on the entry someone is actively typing in so others don't accidentally edit the same sentence.
- **No scroll hijacking:** When someone appends a note below the viewport, show a clickable pill (`New note by J. Diaz`) instead of jumping the reader's screen.
- **Per-user undo:** Undo must revert *only the current user's* operations, never erase a teammate's text. Keep edit history for post-flight review.

---

### 2. Weight and fuel balance sheet (structured, safety-critical form)
**Why char-by-char CRDT fails here (and why even field-level LWW is unsafe):**
1. **Character splicing invents plausible fake numbers:** Dispatcher A edits fuel from `12000` to `14500` while Dispatcher B edits it to `12500`. A character merge can produce **`142500`** or **`124500`** — a value nobody typed.
2. **Live keystroke streaming corrupts readers' view:** Pushing `1` → `12` → `120` → `1200` → `12000` causes flashing recalculations and false overweight/CG warnings on other screens.
3. **Cross-field invariants break silently:** A reduces cargo while B adds passengers; each edit merges individually, leaving total weight or center-of-gravity out of limits with no single validation pass.
4. **Silent sign-off invalidation (critical):** If Captain A signs off on `cargo = 2,400` and Dispatcher B's offline edit merges `cargo = 3,100` afterward, a naive auto-merge leaves **`status = Signed off`** attached to numbers the signer never approved.

**Concurrency model:**
- Use **server-authoritative optimistic concurrency control (OCC)** with monotonic revisions (`Rev 1`, `Rev 2`, …).
- Users edit a **local draft** and submit an atomic changeset (`{ baseRevision, changes }`). Avoid hard pessimistic locks on flaky connections (a disconnected tablet can strand a flight); use soft warnings instead.
- On save, the server **re-validates all cross-field invariants** (totals, CG envelope, required fields) before accepting the revision.
- If `baseRevision` is stale, **do not silently overwrite** — show a reconciliation diff: *your draft vs. committed Rev N (who, when, recalculated totals)* and let the user discard, keep theirs, or explicitly reapply.
- **Bind sign-off to an exact revision.** Signing off a stale revision must fail and prompt re-review. Any committed change to passengers, cargo, or fuel **must require an explicit Amend/Reopen action**, **immediately revoke sign-off** (`Signed off Rev 4` → `Draft / Re-sign-off required Rev 5`), preserve Rev 4 immutably, and notify the prior signer.
- **Offline rule:** Permit local draft notes clearly labeled **`Offline — not submitted / not official`**. Block official commits and sign-off until reconnected and reconciled against the live revision.

**Presence UX:**
- **No live cursors or streamed digits.**
- Header shows **viewers vs. draft editors**, plus the **official state**: `Rev 4 · Signed off by M. Chen 14:12`.
- Field-level badge only: `Sam has an unsaved edit here` — signals coordination without exposing half-typed numbers.
- Persistent banner if the server advances while you hold a draft: `Updated to Rev 5 by A. Diaz — review changes before saving`.
- Clearly separate **local preview totals** from **server-validated committed totals**.

---

### 3. Gate turnaround board (quick status cards)
**Why char-by-char CRDT fails here:** There is no text to merge. Modeling status cards as text CRDTs invites nonsense states (like concatenated enum labels) and obscures the real rules: `Fueling`, `Catering`, and `Cabin Check` are independent discrete statuses, while **`Ready` is a composite gate**.

**Concurrency model:**
- Send **explicit, idempotent state commands** (`set Catering = Complete`, `expectedState`), **never blind `toggle` commands**. If two leads both tap a toggle button, the second tap flips the card back off.
- **Same-intent conflict** (both tap `Complete`): succeed cleanly as a no-op and keep the first confirmed actor (log both in history).
- **Stale regression conflict** (Lead A marks `Fueling = Complete`; Lead B, offline from stale state, marks `In Progress`): don't silently undo `Complete`. Prompt confirmation/resolution (`Fueling was marked Complete by Lee at 14:20 — keep Complete or reopen?`).
- **Guard `Ready` with server preconditions:** Only allow `Ready` when prerequisite cards are `Complete` (or via a role-gated, logged **Override** with reason). If a synced command later reopens `Catering`, **`Ready` must automatically revert to `Not ready`** and alert the gate lead and dispatcher.
- **Optimistic, but visually honest offline taps:** Ramp leads on phones/tablets with gloves and spotty tarmac Wi-Fi need instant feedback — *and* must not mistake an unuploaded tap for a confirmed `Ready`. Render unacked taps with a distinct pending style (dashed outline + clock icon / `Pending sync`) until the server confirms.

**Presence UX:**
- Skip cursors, typing indicators, and per-card avatar stacks — keep the board scannable at arm's length in glare.
- **Put actor + timestamp directly on each card:** `Fueling · Done · K. Patel · 14:18`.
- **Brief remote-update highlight** (border pulse + non-blocking toast like `Catering marked Done by D. Kim`) respecting `prefers-reduced-motion`; encode status with **icon + text label**, never color alone.
- **Header-level count** (`4 active at Gate B12`, tappable to see who/which role).
- **Undo toast (5–8 s)** for gloved-finger mis-taps (instead of confirmation modals on every tap), backed by a compact gate activity log.

---

### How to keep the backend uniform for engineering
Standardize the **infrastructure**, specialize only the **reducer/conflict policy**:

- **Share across all 3 screens:** WebSocket/event channel + REST fallback, auth/RBAC, flight/gate-scoped presence heartbeats, append-only audit log, offline retry queue, and a consistent sync-state vocabulary (`Synced`, `Syncing…`, `Offline — pending`, `Conflict`).
- **Keep distinct (3 small domain handlers):**
  1. Text CRDT handler → Debrief memo
  2. Versioned OCC transaction + invariant & sign-off validator → Weight & fuel balance sheet
  3. Explicit state-transition command handler with preconditions → Gate turnaround board

---

### Key scenarios to test before launch
- Two offline users edit the same fuel field from `12000` (`14500` vs `12500`) → verifies no spliced number, conflict diff shown, totals re-validated.
- Dispatcher commits a cargo edit after Captain signs off → verifies sign-off clears automatically, prior revision stays immutable, and signer is alerted.
- Offline ramp lead taps `Ready` while another lead reopens `Catering` → verifies `Ready` shows `Pending` while offline, then resolves to `Not ready` with a visible alert on reconnect.
- Two ramp leads tap `Fueling Done` simultaneously → verifies idempotent success (never toggles back off).
- Coordinator hits `Cmd+Z` in the debrief memo right after a teammate types → verifies only their own edit is undone.
