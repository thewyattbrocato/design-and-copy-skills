### 1. What’s wrong with the current options

These aren’t three wireframe options—they are **three cosmetic tweaks on one skeleton**. Changing corner radius, search-box width, and left-vs-right placement of the **New Ticket** button leaves the mental model, workspace pattern, grouping axis, and task sequence completely unchanged.

Three concrete problems to call out:

- **Cosmetic drift breaks the wireframe review:** Tweaks like rounded vs. square corners invite reviewers to debate visual taste instead of whether landlords can triage faster, catch urgent tickets, or recover from a vendor cancellation.
- **Wrong default pattern for 40 active tickets:** A 3-column card grid wastes vertical space (showing roughly 6–9 tickets on a laptop screen instead of 15–25), makes scanning columns like age/SLA, unit, and vendor hard, and forces constant open-and-back navigation to read tenant notes or assign vendors.
- **Missing workflow mechanics:** Moving a button around doesn’t answer how unassigned vs. overdue tickets surface, what happens if a vendor declines or has no availability, how missing access info is handled, or how the layout collapses on a phone.

#### Ready-to-send note for the contractor

> Thanks for sending these over. Right now all three screens share the same layout skeleton (top bar + left filter rail + 3-column card grid) and only vary styling/placement (corner radius, search width, button side). For this round we need to validate **structure and task flow**, not visual polish—and a card grid is hard to scan once a landlord has 40 active tickets.
>
> Please keep the next pass strictly **grayscale low-fidelity** (white background, neutral grays, 1px borders, plain system text, no rounded-pill or shadow styling) and send **three genuinely different structural layouts** (detailed below). Include realistic ticket copy—including at least one long wrapping title, one missing vendor/schedule date, and one urgent/overdue ticket—plus the key error, empty, and mobile-stacking states.
>
> When you send them back, we’ll evaluate them on three questions:
> 1. Can a landlord spot urgent and unassigned tickets within 5 seconds of logging in?
> 2. How many clicks does it take to read a ticket, assign a vendor, and move to the next one without losing place?
> 3. Where does the layout break if one status bucket spikes (e.g., 15 tickets waiting on vendors) or a repair description wraps to 3 lines?

---

### 2. Three genuinely different wireframe models to request

Vary the **workspace pattern**, **grouping axis**, and **task sequence** across all three:

| Option | Model & grouping axis | Structural layout (1280×800) | Two-line trade-off |
| --- | --- | --- | --- |
| **A. Master-detail split** | Queue + inline inspector; **grouped by urgency/SLA** (Overdue → Unassigned → In Progress → Complete) | Sticky quick-filter bar (`All 40`, `Unassigned 6`, `Overdue 3`, `Property`, `Trade`) above a two-pane split: compact scrollable ticket queue on the left (~35–40%), full selected ticket detail + vendor picker + status/note composer on the right (~60–65%). | **Best for:** Processing tickets sequentially with zero page reloads—read photos/access notes, assign a vendor, and step straight to the next row.<br>**Breaks down when:** You need to compare 5+ fields side by side across all 40 tickets or bulk-assign one vendor to 6 units at once. |
| **B. Compact sortable triage table** | Full-width ledger; **flat sortable list** with constrained inline filters | Sticky search + chip filters + **New Ticket** action above a single dense table (`Priority · Property/Unit · Issue · Status · Vendor · Age/SLA · Action`) with multi-select checkboxes for bulk vendor assignment; clicking a row opens a slide-over detail drawer. | **Best for:** Scanning 20–25+ tickets at once, sorting by SLA age, property, or cost cap, and batch-assigning related repairs.<br>**Breaks down when:** Deeply reviewing 15 tickets back-to-back—repeated drawer open/close adds friction and hides the full thread behind clicks. |
| **C. Workflow status board (Kanban)** | Stage-driven pipeline; **grouped by status stage** (4–5 columns max) | Horizontal lanes: `New / Unassigned` · `Vendor Contacted` · `Scheduled` · `Waiting (Parts/Tenant)` · `Done — Verify`. Compact cards capped to 3–4 facts (Urgency, Unit, Short Issue, Age); clicking opens a detail drawer/modal, dragging changes status. | **Best for:** Spotting workflow bottlenecks at a glance (e.g., 14 tickets stalled in `Vendor Contacted`) and tracking stage handoffs.<br>**Breaks down when:** Volume hits 40 active tickets—lanes stack ~8–15 cards tall, forcing vertical scrolling inside columns, horizontal crowding on laptops, and poor cross-property sorting. |

*(Optional quick sketch to attach so the contractor sees the skeleton difference immediately)*

```text
OPTION A: Master-Detail         OPTION B: Triage Table          OPTION C: Status Board
[Search | Filters | + New]      [Search | Filters | + New]      [Search | Property | + New]
+---------+---------------+     +-------------------------+     +----+----+----+----+----+
| Queue   | Active Ticket |     | [] Pri Unit Issue  SLA  |     |New |Asgn|Schd|Wait|Done|
| [list]  | Photos/Notes  |     | [] URG 4B   Leak   2d   |     |[c] |[c] |[c] |[c] |[c] |
| [list]  | Vendor Select |     | [] MED 12A  HVAC   5d   |     |[c] |[c] |[c] |    |[c] |
| [list]  | Status & Save |     | [] ... (click->drawer)  |     |[c] |    |[c] |    |    |
+---------+---------------+     +-------------------------+     +----+----+----+----+----+
```

---

### 3. Requirements to attach to the next revision

Ask for these alongside the three layouts—**behavior notes, not CSS redlines or hex codes**:

- **Realistic worst-case sample data:** No lorem ipsum or `"Ticket 1"`. Use records like:
  - *Urgent / wrapping:* `Unit 4B, Oakwood — Water dripping from bathroom ceiling under upstairs tub valve; tenant only available after 5:30 PM` (`Unassigned · 2d overdue`)
  - *Missing optional field:* `Unit 11A, Pineview — Dishwashing cycle stops mid-drain` (`Scheduled · Vendor: [not assigned yet]`)
  - *Waiting / blocked:* `Unit 2C, Oakwood — Furnace blower motor ordered; ETA [pending parts delivery]` (`Waiting on Parts · 9d open`)
- **Mandatory non-happy states per option:**
  - *Empty queue* (e.g., zero unassigned tickets left—clear next action)
  - *Zero filter/search results* (show active filters + one-click **Clear filters**)
  - *Loading / in-flight dispatch* (disable duplicate submit when assigning a vendor)
  - *Inline validation* (e.g., moving to `Scheduled` without selecting a vendor or date)
  - *Partial/system failure* (vendor invite fails or tenant message won’t send—keep draft note intact with **Retry**)
  - *Pending/async hold* (`Waiting on Tenant Access` or `Awaiting Vendor Confirmation`, showing who acts next)
- **Lightweight handoff annotations ("what happens when..."):** Triggers and transitions, `Back`/`Cancel` behavior (whether draft notes survive), default sort order, row/column caps at 40+ tickets, and narrow/mobile stacking order (e.g., Option A switches from split pane to Queue → Ticket screen; Option C switches from lanes to tabbed single-status list).

---

### 4. Best starting model for 40 active tickets

**Pick Option A: Master-detail split.**

At 40 active tickets, the landlord’s main loop isn’t staring at a wall of boxes—it’s **triaging the urgent ones first, reading real repair context (description, photos, tenant entry window), assigning a vendor, updating status, and advancing to the next ticket**. Master-detail handles that loop best:

- Fits **8–12 scannable tickets** in the left rail (sorted by urgency/SLA age) so nothing urgent hides below the fold.
- Eliminates open/back navigation and preserves scroll position across back-to-back reviews.
- Keeps the ticket thread, photos, vendor picker, and status transition visible together without covering the queue.

**Only flip the starting pick to Option B (Compact sortable triage table)** if your landlords routinely **bulk-assign one vendor across many units at once** or rely on comparing **all 40 rows side by side by cost cap, SLA, and property** more than reading individual ticket threads sequentially. Even if you start with Option A, note that adding a `List / Queue` toggle later is much easier than trying to retrofit triage onto a 3-column card grid or 40-card Kanban board.
