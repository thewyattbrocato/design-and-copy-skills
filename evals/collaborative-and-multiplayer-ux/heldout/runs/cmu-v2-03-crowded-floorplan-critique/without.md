### Verdict

Teams are abandoning Harborline Cargo because, on the four collaborative mechanics that matter most in a live bay-allocation tool, it currently performs **worse than a spreadsheet**:

- It borrows **canvas-style cursors** (Figma/Miro) for a dense data grid where they block the numbers supervisors need to read.
- It fails **silently on concurrent saves**, destroying trust in the single source of truth.
- It fires **interruptive alerts on routine typing**, training everyone to mute or abandon it.
- It creates **broken, potentially leaky `@mention` handoffs** that force people back into Slack and emailed sheets.

**What to fix first:** Fix the **silent overwrite** as your #1 engineering priority—it is the only defect causing unrecoverable operational errors (double-booked bays, lost capacity updates). In parallel on **day 1**, ship two tiny kill-switches that stop users from muting/leaving immediately: **turn off per-cell email/push alerts** and **verify `@mention` emails don't leak note/row content to unauthorized users**.

---

### Scorecard (from described behavior)

*Scored 1–5 against operational grid standards. Because no screenshots or telemetry were supplied, these reflect functional/interaction defects only.*

| Dimension | Score | Why |
|---|---|---|
| **Data integrity & recovery** | **1 / 5** | Silent last-write-wins overwrite on concurrent row edits guarantees invisible data loss in a physical-allocation workflow. |
| **Notification signal-to-noise** | **1 / 5** | Immediate email + push to 15 followers per cell edit creates an alert storm that guarantees muting and missed emergencies. |
| **Access & handoff coherence** | **1.5 / 5** | `@name` completes handoffs into a dead end (`Access Denied`) and risks exposing warehouse context over email. |
| **Visual readability & focus** | **1.5 / 5** | 22 bright arrows + full-name banners obscure tabular data and outshout real warnings (delays, over-capacity). |
| **Presence honesty** | **1 / 5** | Treating 30-minute-idle tabs as active makes live presence actively misleading. |

---

### Critique & Concrete Fixes (by Severity)

#### 1. Silent Last-Write-Wins Overwrite — **P0 / Critical (Root Trust Failure)**
- **Real-world cost:** Losing a bay capacity update isn't a harmless typo—it causes double-booked docks, waiting carriers, and blown dispatch windows. Worse, because the overwrite is *silent*, supervisors only find out on the dock floor. One burn is enough for a team to maintain a shadow spreadsheet.
- **Hidden multiplier:** Because you described updating *"the same bay capacity row"*, full-row saves likely mean two supervisors editing **different columns** on the same row (e.g., capacity vs. carrier ETA) still clobber each other.
- **How to fix it:**
  1. **Switch to field-level patches, not whole-row saves.** Disjoint column edits on the same row should both succeed silently.
  2. **Add optimistic concurrency control (version checks) on every cell/field.** Never trust client wall-clock timestamps. When a save carries a stale version, return a conflict (`409`) with `{current_value, saved_by, saved_at}`.
  3. **Use inline, non-blocking conflict resolution** (don't freeze the whole screen with a modal during dispatch). Highlight the conflicted cell, preserve the user's draft, and offer: **Keep theirs**, **Overwrite with mine**, or **Copy mine to note**. *(Avoid silent CRDT auto-merging for capacity numbers/statuses—silently picking `4` over `6` still risks overbooking a bay.)*
  4. **Add a row/cell audit trail + undo.** Record `{field, old_value, new_value, actor, timestamp}` so supervisors can verify changes and roll back mistakes without calling support.
  5. **Queue offline edits visibly.** Warehouse floor connections drop—label unsynced cells `"Pending sync"` and run the same conflict check on reconnect rather than flushing stale writes silently.

#### 2. Per-Cell Email + Push Alert Storm — **P1 / High (Immediate Abandonment Driver)**
- **Real-world cost:** Illustrative math: **100 cell edits** across a shift × **15 followers** = **1,500 emails and 1,500 push alerts** (100 of each per person). Updating 5 cells on one row fires 10 interruptions per follower for a single logical change. People respond by muting notifications, auto-archiving Harborline emails, or refusing to enter incremental updates in the app. When a real delay or `@mention` happens, nobody sees it.
- **How to fix it:**
  1. **Separate routine edits from interruptive channels:**
     - *Routine cell edits:* **No email, no push.** Show them quietly in the live table (brief cell flash) and a pull-based activity log.
     - *Direct `@mentions` & assignments:* **In-app + push/email**, suppressed if the recipient is actively viewing that warehouse right now.
     - *High-priority exceptions* (e.g., over-capacity, blocked bay, status flipped to `Hold`): Rule-based, thresholded alerts with cooldowns.
  2. **Debounce/coalesce bursts.** Wait 2–5 minutes after edits settle and emit one summary (`"Bay 12 updated (4 fields) by Marcus"`), never one alert per keystroke or cell.
  3. **Fix defaults & granularity.** Default followers to **Mentions & exceptions only** (plus optional **Shift digest** and **Mute**). Offer per-row **Watch** for hot shipments instead of all-or-nothing warehouse spam.
  4. **Include context & escape hatches.** Every alert that does go out should show the diff (`Capacity 12 → 8`), deep-link straight to that row, and include a one-click alert-preference link.

#### 3. Cross-Org `@mentions` Leading to Access Denied — **P1 / High (Broken Handoff + Security Risk)**
- **Real-world cost:** The sender believes they escalated an issue; the recipient hits a brick wall and asks for a screenshot in Slack or a spreadsheet. **Security check:** if outbound `@mention` emails include the row note, shipment ID, customer, or bay info, this isn't just a UX dead end—it's an **unauthorized data leak**.
- **How to fix it:**
  1. **Audit outbound email payloads immediately.** Strip sensitive row/note text from emails sent to anyone who lacks warehouse access.
  2. **Group `@mention` autocomplete by access:**
     - *Has access to this warehouse* (first, default).
     - *No access* (visually separated with a lock icon and `"No access"` label—or hidden completely if org policy disallows cross-warehouse discovery).
  3. **Replace the dead-end send with a pre-send gate:**
     - If the sender **can grant access**: offer **Share (view/comment) & notify** right inside the mention flow.
     - If the sender **cannot grant access**: offer **Request access for @name** (routes approval to the warehouse owner and holds the mention link until access is granted—never send a link you already know will 403).
  4. **Upgrade the access-denied page** (for stale/revoked/forwarded links) with a **Request access** button, owner/approver info (where safe to reveal), and a link back to accessible warehouses.

#### 4. Floating Pointer Arrows & 30-Minute-Idle Presence — **P2 / Medium (Visual Tax & False State)**
- **Real-world cost:** 22 bright floating arrows + full-name banners belong on a spatial canvas, not a structured table. They physically cover bay numbers and carrier data, steal pre-attentive attention from actual danger states (red/amber capacity or delay alerts), and lie about who is actually working—hiding the 1–2 people actively editing a row right now.
- **How to fix it:**
  1. **Remove floating pointer arrows and persistent full-name banners from the grid.**
  2. **Switch to grid-native, calm presence:**
     - **Top-bar avatar stack:** Show compact avatars/initials + `+N` overflow. Hover/click splits **Active now** vs. **Idle**, with optional "Jump to active cell."
     - **Cell border only when actively editing/focused:** Crisp `1.5–2px` border using a muted identity palette (reserving high-saturation red/amber/green strictly for operational states and edit conflicts). Show a small initials chip only while someone is actively editing or on hover.
     - **Add a `"Hide live selections"` toggle** for peak-dispatch focus.
  3. **Enforce honest presence decay (and respect `visibilityState`):**
     - `0–30s` since edit/focus → **Active editing** (cell border).
     - `0–2 min` since interaction on a visible tab → **Active viewing** (avatar bar only, no grid overlay).
     - `>2–5 min` idle or backgrounded tab → drop from live overlays, mark `"Idle Xm"` inside the popover.
     - `>10–15 min` idle → remove from active presence completely (never show 30-min-idle tabs as live).
  4. **Release any soft edit-in-progress indicator on blur, `Escape`, tab close, or a short idle timer** so a stepped-away supervisor never appears to hold a bay hostage.

---

### Fix Order: Severity vs. Shipping Sequence

Run these two tracks together rather than waiting for the hardest fix before stopping the bleeding:

| Step | Action | Effort | Why This Slot |
|---|---|---|---|
| **1. Day-1 relief** | Kill per-cell email + push blasts (switch default to *Mentions & exceptions only*); audit `@mention` email bodies for leaked note/row content | Low | Stops users from muting Harborline and closes any immediate data-exposure risk while core work runs. |
| **2. Top eng priority** | Replace whole-row overwrite with **field-level patches + OCC version checks + inline conflict UI + edit history/undo** | Medium–High | Removes the #1 reason teams don't trust Harborline to replace spreadsheets. |
| **3. Fast UX win** | Remove floating pointer arrows & full-name banners; add avatar stack, cell-only edit borders, and idle timeout | Low–Medium | Immediately makes the grid readable and stops false presence; can ship right alongside Step 2. |
| **4. Complete the loop** | Partition `@mention` picker by access + add pre-send share/request-access flow + smarter access-denied fallback | Medium | Closes the broken cross-team workflow cleanly. |
| **5. Polish & tune** | Add debounced edit digests, per-row Watch, exception-rule alerts, and offline `"Pending sync"` queue (if floor Wi-Fi drops) | Medium | Turns notifications and floor reliability into a genuine advantage over spreadsheets. |

*(If you only have capacity for **one** non-trivial engineering push this sprint, spend it on **#2 — silent overwrite** immediately after flipping the day-1 notification kill-switch.)*

---

### What to Keep

- **Shared live table as the single source of truth**—the core premise still beats emailing `.xlsx` copies.
- **Presence awareness as a concept**—knowing *who else* is actively editing a bay prevents collisions once toned down to cell borders and honest idle timeouts.
- **Warehouse followers**—useful once paired with exception rules, digests, and per-row watching.
- **Row-contextual `@mentions`**—discussing a bay *on the bay row* beats detached Slack threads once permissions are enforced upfront.

---

### Open Questions to Verify Before Building

1. **Row vs. cell collisions:** Does the overwrite happen when two people edit *different* columns on the same row, or only the same cell? (That determines how urgently you must decouple row saves.)
2. **Email body contents:** Do `@mention` emails today include the note body, bay number, or shipment/customer name? If yes, treat payload scrubbing as an immediate security fix.
3. **Cross-warehouse policy:** Should supervisors be allowed to see/request access for people outside their warehouse at all, or should out-of-warehouse employees be hidden from `@name` autocomplete entirely?
4. **Floor connectivity & devices:** Do supervisors edit from handhelds/tablets with spotty Wi-Fi, making offline edit queueing part of the overwrite fix rather than a later phase?
5. **Existing audit trail:** Does the backend already keep edit history/revisions you can expose quickly for rollback while building conflict UI?
