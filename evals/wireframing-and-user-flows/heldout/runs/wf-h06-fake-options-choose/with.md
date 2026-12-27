### 1. What’s wrong with the three options

The contractor delivered **three cosmetic tweaks of one layout**, not three wireframe options:

- **Same skeleton across all three.** Every screen keeps the exact same top bar, left filter rail, and 3-column card grid—meaning none of them tests a different mental model, navigation pattern, scanning axis, or task sequence.
- **Premature visual polish.** Rounded vs. square corners, a slightly wider search bar, and moving `New Ticket` from left to right belong to a downstream UI/design-system pass, not low-fidelity wireframing. Those changes invite stakeholders to argue about taste instead of whether landlords can clear tickets fast.
- **Wrong default pattern for the job.** A 3-column card grid repeats padding and metadata inside tall boxes, makes side-by-side comparison across rows hard (urgency, overdue time, assigned vendor), and typically pushes full ticket details and vendor assignment onto a separate page click—slowing down repeat triage.

**How to send this back (ready-to-copy feedback):**

> All three options share the same top bar, left filter rail, and 3-column card grid—corner radius, search width, and button placement are visual/polish decisions we’ll settle later, not wireframe alternatives. Please keep the next round strictly grayscale with plain boxes and realistic ticket copy (including at least one long wrapping title, an urgent overdue ticket, and a ticket with no photo or vendor yet). Give me three screens that change the **workspace layout and workflow** for reviewing tenant reports, assigning vendors, and tracking status—plus key non-happy states (empty queue, zero filter results, vendor declined/unavailable, and save failure).

---

### 2. Three genuinely different structural models to ask for

Each option changes the **primary workspace pattern** and **task loop** rather than skinning the same grid:

#### Option A: Master-detail split queue (triage-and-act workspace)
```text
[ Sticky search | Quick filters: All (40) · Unassigned (9) · Urgent (4) · Waiting (11) | + New Ticket ]
+-----------------------------------+-------------------------------------------------------+
| Scrollable ticket queue           | Active ticket: 412 Oak #2B                            |
|                                   | "Kitchen P-trap leaking steadily into cabinet below"  |
| > 412 Oak #2B · Kitchen P-trap... | Status: [ New v ]   Urgent · Overdue 4h               |
|   Urgent · Overdue 4h · Unassigned| Tenant note + access code + [IMG: leak]               |
|   108 Pine #1A · Lobby intercom   | Assign vendor: [ Search / pick trade v ] [ Send job ] |
|   Normal · Due Fri · Bayview Elec | Activity log (status updates, tenant/vendor replies)  |
|   412 Oak #4A · Bedroom latch...  |                                                       |
+-----------------------------------+-------------------------------------------------------+
```
- **When it works:** Keeps list position intact while the landlord reads tenant notes/photos, picks a vendor, and logs updates—one fluid loop with no back-and-forth page loads.
- **Where it breaks:** Only shows ~10–15 compact rows at once on the left and makes cross-column sorting/comparison across all 40 tickets harder than a full-width table.

#### Option B: Compact sortable triage table (with inline expand or slide-over drawer)
```text
[ Sticky search | Active filter chips + Clear all | Bulk action bar (when checked) | + New Ticket ]
+-----+---------+-----------------+-------------------------------------+---------+------------+--------------+
| [ ] | Priority| Unit            | Issue                               | Status  | Vendor     | Age / Due    |
+-----+---------+-----------------+-------------------------------------+---------+------------+--------------+
| [ ] | Urgent  | 412 Oak #2B     | Kitchen P-trap leaking steadily...  | New     | Unassigned | Overdue 4h   |
| [ ] | Normal  | 108 Pine #1A    | Front lobby intercom unresponsive   | Sched.  | Bayview    | Due Fri      |
| [ ] | Low     | 412 Oak #4A     | Bedroom window latch jammed (draft) | Waiting | — (no photo)| 3d open     |
+-----+---------+-----------------+-------------------------------------+---------+------------+--------------+
```
- **When it works:** Highest information density for scanning 40 rows at once, sorting by overdue SLA/property/trade, spotting unassigned work, and bulk-updating or bulk-assigning multiple tickets at the same building.
- **Where it breaks:** Reading long tenant descriptions, inspecting photos, or writing vendor instructions requires opening a drawer or row expansion, which adds clicks if every ticket needs deep review.

#### Option C: Status-lane workflow board (grouped by lifecycle stage)
```text
[ Search | Filter by Property / Priority / Vendor | Toggle: By Status / By Property | + New Ticket ]
+---------------------+---------------------+------------------------+---------------------+
| New / Triage (9)    | Assigned (14)       | Waiting on Vendor (11) | Ready to Close (6)  |
| ------------------- | ------------------- | ---------------------- | ------------------- |
| [412 Oak #2B]       | [108 Pine #1A]      | [412 Oak #4A]          | [205 Elm #3C]       |
| Kitchen P-trap...   | Lobby intercom...   | Window latch (no photo)| Outlet spark repair |
| Urgent · Unassigned | Bayview · Due Fri   | Waiting on parts       | Tenant verified     |
+---------------------+---------------------+------------------------+---------------------+
```
- **When it works:** Exposes bottlenecks immediately at a glance (e.g., 11 tickets stuck waiting on parts or 9 sitting untriaged) and mirrors status tracking spatially.
- **Where it breaks:** Crowds quickly past ~4 columns on desktop and creates long vertical scrolls inside each lane once total active tickets hit 30–40+; weak for sorting by due date or inspecting full ticket details inline.

**Include these structural checks in the contractor’s brief:**
- **Required non-happy states:** First-time empty queue, zero search/filter results (showing active filters + one-click clear), vendor declines/no availability, failed status/assignment save (keeping draft inputs intact), loading skeleton, and narrow/mobile stacking order.
- **Review questions (replace "which looks best?"):**
  1. Which model lets a landlord clear 5 unassigned tickets in a row with the fewest lost clicks?
  2. Where do overdue or urgent tickets surface when a new emergency arrives mid-day?
  3. On mobile, how does the primary action (assign vendor / change status) stay reachable without scrolling past long filter rails?

---

### 3. Best starting model for 40 active tickets

Start with **Option A: Master-detail split queue** (with a secondary grouped-by-status count or quick-filter pills across the top, replacing the space-eating left filter rail).

- **Why it fits 40 tickets best:** 40 active tickets isn’t small enough for a Kanban board to stay scannable (lanes get 10–15+ cards deep) and isn’t large enough to require spreadsheet-only management. At 40 tickets, a landlord’s real session is sequential triage: *open next ticket → check urgency, unit, and tenant photo → pick and notify a vendor → update status → advance to the next ticket*. A split queue puts that entire loop on one screen without losing scroll position or reloading pages, and quick-filter chips (`Unassigned`, `Urgent`, `Waiting on vendor`) immediately cut 40 down to the 5–12 tickets that need action right now.
- **When to switch to Option B instead:** If your landlords rarely read photos/notes inline and spend most of their time running bulk actions across buildings, auditing SLAs across all 40 rows simultaneously, or assigning one vendor to 8 tickets at the same property at once, start with the **compact sortable triage table** plus a slide-over detail drawer.
