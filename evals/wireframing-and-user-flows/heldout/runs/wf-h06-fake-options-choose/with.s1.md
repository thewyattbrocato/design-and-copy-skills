### 1. What’s wrong with these options

Those are **three cosmetic tweaks of one layout**, not three wireframe options:

* **No structural divergence:** All three keep the same top bar, left filter rail, and 3-column card grid. Varying corner radius, search-box width, or a button’s left/right position doesn’t test a different navigation model, grouping axis, or task sequence.
* **Wrong fidelity layer:** Corner radii belong to visual design, not low-fidelity wireframes. Presenting them invites reviewers to debate aesthetics instead of workflow and bottlenecks.
* **Poor default pattern for the job:** A 3-column card grid forces left-to-right *and* top-to-bottom scanning, repeats field labels on every card, and buries urgent or unassigned repairs when ticket counts grow past a handful.
* **Missing flow and non-happy states:** Static screens don’t show how vendor assignment works, what happens when filters return zero matches, or how the landlord recovers if a vendor declines or a notification fails.

**How to explain it to the contractor (ready to send):**
> “Thanks for sending these over. Right now all three screens share the same structure—top bar, left filter rail, and 3-column card grid—and only differ in styling and small placements (corner radius, search width, and button side). At the wireframe stage, I need us to lock structure and task flow before visual polish, so please keep the next round strictly grayscale with plain borders and system fonts.
>
> Please send back **three structurally different layouts** that each test a different way of reviewing tickets, assigning vendors, and tracking status—not variations of the card grid. Use realistic maintenance data (including a long wrapping issue title, an urgent ticket, an unassigned ticket, and a missing access note) and include numbered behavior notes plus key non-happy states (empty queue, zero filter results, loading, inline validation when scheduling without a vendor, vendor-assignment failure with retry, and mobile stacking).”

---

### 2. Three genuinely different structural models to request

Each option changes the **primary workspace pattern** and **grouping axis**:

#### Option A — Master-Detail Split (Queue + Active Ticket)
* **Structural axis:** Split-pane workspace—scrollable inbox on the left, full ticket and vendor-dispatch workspace on the right (no page reloads).
```text
+-----------------------------------------------------------------------+
| [Search address, tenant, vendor...]  [All 40] [Urgent] [Unassigned]  + New Ticket |
+-----------------------------+-----------------------------------------+
| Sorted: Urgency > Age       | 412 Oak St #3B - Kitchen sink P-trap    |
|                             | leaking into downstairs ceiling (Urgent)|
| > [URGENT] 412 Oak #3B      | Status: [New v]  Access: [None entered] |
|   Kitchen sink leak...      | Photos: [IMG: wet cabinet] [IMG: stain] |
|   Unassigned | 2h old       |                                         |
|                             | Assign vendor: [Select HVAC/Plumbing v] |
|   [HIGH] 88 Pine Ave #1A    | Next slot: [Pick date]  [Send Dispatch] |
|   No hot water since...     |-----------------------------------------|
|   Ace Plumbing | 1d old     | Activity & tenant notes                 |
|                             | • Tenant reported water drip at 8:14 AM |
+-----------------------------+-----------------------------------------+
```
* **Trade-off:** Speeds up sequential triage and vendor dispatch because you inspect photos, read notes, and assign a vendor without losing your place in the queue. Breaks down when you need a bird’s-eye comparison across all 40 tickets (e.g., auditing age, property clusters, or vendor load at once) or on narrow screens where the split collapses into separate list and detail screens.

#### Option B — Status-Lane Board (Workflow Columns)
* **Structural axis:** Spatial grouping by lifecycle stage (4 columns max), with a slide-over drawer for vendor assignment and thread details.
```text
+-----------------------------------------------------------------------+
| [Search...]  [Property: All v] [Vendor: All v] [Clear]  + New Ticket  |
+----------------+----------------+-------------------+-----------------+
| NEW / TRIAGE 9 | ASSIGNED 14    | IN PROGRESS 12    | READY TO CLOSE 5|
+----------------+----------------+-------------------+-----------------+
| [URGENT]       | 88 Pine #1A    | 204 Elm #2C       | 15 Maple #4     |
| 412 Oak #3B    | No hot water   | Broken deadbolt   | Dryer vent lint |
| Kitchen leak   | Ace Plumbing   | LockPro | 3d      | Mike H. | Done  |
| Unassigned| 2h | Appt: Tue 10AM | Waiting on parts  | [Verify & Close]|
|----------------+----------------+-------------------+-----------------+
| (+8 more...)   | (+13 more...)  | (+11 more...)     | (+4 more...)    |
+----------------+----------------+-------------------+-----------------+
```
* **Trade-off:** Makes workflow bottlenecks obvious at a glance (for example, 14 tickets piling up in `Assigned` waiting on vendor confirmation) and matches clear stage-to-stage movement. Breaks down at 40 tickets: uneven lanes force tall vertical scrolling inside narrow columns, horizontal space gets cramped past 4 stages, and cross-lane sorting by urgency or property becomes hard.

#### Option C — Compact Sortable Table + Slide-Over Drawer
* **Structural axis:** High-density tabular list for cross-ticket scanning, paired with progressive disclosure (inline vendor picker or right-hand drawer) for full ticket context.
```text
+-----------------------------------------------------------------------+
| [Search...] [All 40] [Urgent 4] [Unassigned 9] [Overdue >48h 6]  + New Ticket |
| Property: [All v]  Vendor: [All v]  Status: [Open v]   Clear filters  |
+-----------------------------------------------------------------------+
| Priority | Unit / Property | Issue                  | Status   | Vendor       | Age |
|----------|-----------------|------------------------|----------|--------------|-----|
| URGENT   | 412 Oak St #3B  | Kitchen sink P-trap    | New      | [Assign v]   | 2h  |
|          |                 | leaking into ceiling   |          |              |     |
| HIGH     | 88 Pine Ave #1A | No hot water since AM  | Assigned | Ace Plumbing | 1d  |
| NORMAL   | 204 Elm St #2C  | Rear deadbolt sticking | Waiting  | LockPro      | 4d  |
| NORMAL   | 19 Cedar Ct #1  | Patio light out        | New      | [Assign v]   | 6h  |
| (Rows sorted by Priority > Age; click row -> slide-over detail drawer)|
+-----------------------------------------------------------------------+
```
* **Trade-off:** Lets a landlord scan, sort, and filter all 40 tickets in 2–3 quick scrolls while spotting urgent, unassigned, overdue, or repeat-property issues immediately. Breaks down if almost every decision requires reading long tenant messages and inspecting multiple photos side by side before choosing what to do next (and requires a deliberate column-priority collapse on mobile).

---

### 3. Review rules for the next round

Ask the contractor to deliver the three options with **two safeguards** so you evaluate structure rather than taste:

1. **Required state & behavior annotations (no CSS pixels or hex specs):**
   * **Triggers & recovery:** What happens on `Send Dispatch`, what `Back`/`Cancel` preserves, and inline validation if moving to `Scheduled` without a vendor or date.
   * **Non-happy states:** Empty queue, zero filter results (showing active filters + `Clear filters`), loading skeletons, failed vendor notification (keep draft intact + retry/reassign), pending/waiting indicator showing *who acts next*, and narrow-screen stacking order.
   * **Data bounds:** Default sort order, row truncation/wrap rule for long issue titles, and pagination/cap behavior.
2. **Concrete review questions (skip “which looks cleanest?”):**
   * *“Starting at 8:00 AM with 40 active tickets, which layout shows every urgent or unassigned ticket without scrolling past settled work?”*
   * *“Can you assign a vendor and immediately see whether dispatch succeeded without losing your filtered view?”*
   * *“Where do tickets waiting on a tenant vs. waiting on a vendor get stalled—and can the landlord tell who owes the next move?”*

---

### 4. Best starting model for 40 active tickets

Start with **Option C — Compact Sortable Table + Slide-Over Drawer**.

At 40 active tickets, a landlord is usually juggling multiple properties, vendors, and urgency levels rather than casually browsing a gallery or managing a small 10-card board:

* **Density and single-axis scanning:** 12–20 rows fit on a laptop screen above the fold, so the entire portfolio is 2–3 scrolls away. Aligning Priority, Property, Status, Vendor, and Age in columns makes anomalies (e.g., an unassigned urgent leak, or three repeat tickets at `412 Oak St`) jump out instantly.
* **Fast exception handling:** Quick-filter counts (`Urgent 4`, `Unassigned 9`, `Overdue >48h 6`) plus an inline `[Assign v]` control let the landlord clear routine dispatches straight from the table while reserving the slide-over drawer for tickets that actually need photos, access notes, or vendor messaging.
* **Better scaling than cards or Kanban:** Card grids stretch 40 tickets into excessive scrolling; Kanban lanes skew unevenly and bury urgency inside long columns.

**Only flip to Option A (Master-Detail Split)** if user sessions show this landlord almost always opens tickets sequentially one by one and *must* inspect photos and long tenant threads on nearly every single ticket before picking a vendor.
