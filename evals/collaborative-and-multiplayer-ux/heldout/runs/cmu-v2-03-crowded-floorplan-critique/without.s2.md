Harborline Cargo copies the **visual theater** of real-time collaboration (cursors, constant pings, org-wide mentions) while skipping the **safety guarantees** (conflict handling, permission boundaries, signal filtering). Supervisors drop back to spreadsheets because a noisy tool that silently loses bay capacity edits feels riskier than a plain grid with one owner.

---

### Summary of Findings

| Rank | Issue | Severity | Primary Failure | First Fix |
| :--- | :--- | :--- | :--- | :--- |
| **1** | Silent last-write-wins overwrites | **Critical (P0)** | Data integrity & trust | Cell-level merge + optimistic concurrency + visible conflict prompt |
| **2** | Immediate email + push per cell edit | **High (P1)** | Alert fatigue & abandonment | Default to mentions/exceptions only; coalesce routine edits into digests |
| **3** | Org-wide `@name` emailing restricted links | **High (P1)**\* | Broken workflow & potential data leak | Permission-scope the picker; strip sensitive details from emails |
| **4** | Persistent floating arrows & name banners (incl. 30-min idle) | **Medium-High (P2)** | Unreadable, high-density grid | Remove free-floating pointers; show cell-focus outlines only for active users |

*\*Escalate #3 to **P0** if the mention email currently includes row note text, bay details, or shipment data that an unauthorized recipient shouldn't see.*

---

### Detailed Critique & Concrete Fixes

#### 1. Silent overwrite on simultaneous bay capacity edits — **Critical (P0)**
* **What's broken:** Blind row-level last-write-wins erases the first supervisor's change with no warning, no diff, and no way to know it happened.
* **Why it breaks warehouse ops:** Bay capacity is a physical constraint. When two supervisors think they booked or freed space—and one edit vanishes—the cost isn't rework; it's double-booked bays, stalled trucks, and instant loss of trust in the table as the source of truth.
* **What to fix:**
  * **Merge at the cell/field level** so editing different columns on the same bay row doesn't conflict (e.g., one updates status, another updates ETA).
  * **Use optimistic concurrency (version/ETag check)** on same-cell or coupled capacity edits (e.g., allocated pallets and remaining capacity). On conflict, preserve the second user's typed input, show who won and when (`Current: 12 pallets — Maria, 2 min ago` vs. `Yours: 10 pallets`), and offer clear actions: **Keep theirs**, **Use mine**, or **Edit**.
  * **Warn before submit, don't lock permanently:** Show a brief inline `"Maria is editing"` state on the cell with a short auto-expiry.
  * **Add row audit history + undo:** Every cell needs *who changed what, old → new, timestamp* and one-click revert.
  * **Show honest save states** (`Saving…` / `Saved` / `Needs attention`), assuming warehouse Wi-Fi drops occasionally.

#### 2. Immediate email + push on every cell edit to 15 followers — **High (P1)**
* **What's broken:** High-frequency operational edits (fixing typos, tabbing across fields, shifting bay times) are treated like urgent escalations and blasted to 15 people across two channels.
* **Why it breaks warehouse ops:** A busy shift generates constant alert spam. Within days, followers mute push, auto-archive emails, or stop following warehouses—meaning they miss the alerts that actually matter (bay closures, over-capacity warnings, urgent delays, direct `@mentions`).
* **What to fix:**
  * **Split passive updates from alerts:** Live table sync already updates open tabs; it doesn't need email or push.
  * **Separate routine edits from high-signal events:** Send immediate notifications *only* for explicit `@mentions`, exceptions (e.g., over-capacity, dock hold, cancellation), or status transitions a user specifically watches.
  * **Coalesce and digest routine changes:** Group rapid edits by row/actor over a short quiet window (e.g., 5–15 minutes) into one summary (`"3 fields updated on Bay 4 by Sam"`), or roll them into shift/daily email digests.
  * **Fix defaults & separate channels:** Default followers to *Mentions & critical exceptions* (push for urgent, email for digests). Offer *All changes (digest)* and *Mute* per warehouse.

#### 3. `@name` allows mentioning unauthorized users and emails dead links — **High (P1)**
* **What's broken:** The autocomplete exposes the whole org directory, lets senders believe they looped someone in, and drops the recipient on a dead-end access-denied error.
* **Why it breaks warehouse ops:** Supervisors escalate an issue and move on assuming someone owns it. Meanwhile, the recipient hits a wall—and if the email body quotes the note or bay context, the system just leaked restricted warehouse information outside its permission boundary.
* **What to fix:**
  * **Check the email payload first:** Never include restricted note content, customer/shipment names, or bay metadata in an email sent to someone without warehouse access.
  * **Scope the picker by permission:** Default `@` suggestions to users who can open that warehouse (ranked by recent activity).
  * **Choose one explicit rule for unauthorized people:**
    * *Strict access environments:* Visually mark them `No access` and block sending the mention.
    * *Cross-team escalation environments:* Group them under a secondary `Without access` section, warn *before* sending (`"Jordan can't view Warehouse B"`), and let authorized senders grant access inline or trigger an access request—rather than emailing a broken link.
  * **Fix the landing page:** Even when access is revoked *after* a valid mention, show a clear **Request access** flow identifying the warehouse and owner instead of a dead-end error.

#### 4. Floating pointer arrows & full-name banners for 22 tabs, incl. idle — **Medium-High (P2)**
* **What's broken:** Free-floating Figma-style mouse pointers with full-name banners belong on an open creative canvas, not a dense data grid. Keeping them visible after 30 minutes of idling turns the workspace into permanent clutter.
* **Why it breaks warehouse ops:** Bay numbers, capacities, and timestamps get covered by decorative overlays from people who walked away from their desk. Even with 22 genuinely active users, 22 name banners make scanning impossible.
* **What to fix:**
  * **Kill free-floating pointers and full-name banners on the grid.** In a table, location matters—not mouse trajectory.
  * **Use spreadsheet-grade presence:** Show a thin colored **cell outline** (and small corner initial badge *only* on active focus/edit, never covering the cell value).
  * **Expire presence aggressively:** Consider suggesting a 2–5 minute idle fade-out and dropping indicators completely once inactive (e.g., past 5–10 minutes) or when the tab is backgrounded.
  * **Collapse tab-level presence into the header:** Show a compact avatar stack (e.g., 3–4 initials + `+18`, expandable to see who's *Active* vs. *Idle*) plus an optional toggle to hide live cursors entirely.

---

### What to Fix First (Recommended Order)

Cursors make the tool annoying; silent overwrites make it untrustworthy. If you only declutter the UI, teams will still abandon Harborline the first time a bay gets double-booked.

1. **Right now — Protect data & stop the leak:**
   * Audit `@mention` email bodies immediately and strip sensitive fields for unauthorized recipients.
   * Ship **#1 (conflict protection + cell-level merge + audit history)** so supervisors can trust every saved bay allocation.
2. **In parallel (fast relief) — Stop the alert storm & clear the screen:**
   * Ship **#2 (mute per-cell email/push defaults + coalesce routine edits)**. Also reset/migrate existing followers to the quieter default—don't leave old noisy flags turned on.
   * Ship **#4 (drop floating arrows, add idle expiry, collapse avatars to the header)**. This is low implementation effort and removes the loudest daily annoyance immediately.
3. **Next — Close the permission loop:**
   * Ship **#3 (permission-scoped `@` picker + inline warning/request-access flow)** before pushing cross-team workflows inside row notes.

*Adjacent gap worth checking before asking teams back:* Validate **server-side capacity rules** (atomic checks so concurrent valid edits can't silently exceed a bay's max capacity) and test **keyboard-first editing** (Tab/Enter/undo) with one shift/warehouse before rolling out broadly.

---

### What to Keep
* **Live data sync:** Real-time bay updates without refreshing are Harborline's real edge over emailed spreadsheets—keep them, just reflect changes with a brief, subtle cell highlight instead of banners and emails.
* **Header presence:** Knowing *who* is currently working on the warehouse reduces duplicate work once it's collapsed out of the grid.
* **Contextual `@mentions`:** Escalating directly inside a bay row beats scattered side-channel emails once permissions are enforced.
* **Warehouse followers:** Subscriptions are useful when tied to exceptions and digests instead of raw cell saves.

### Quick Check to Verify the Fixes Worked
Track whether the shift-pilot warehouse sees: (1) zero silent overwrites / disputes over "who changed this bay," (2) alert mute/unsubscribe rates drop once routine edits stop firing immediate pings, (3) zero access-denied hits from `@mention` links, and (4) active supervisors staying in Harborline instead of exporting side spreadsheets.
