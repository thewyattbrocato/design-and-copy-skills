### 1. How to explain what's wrong

The core issue is simple: **they gave you three cosmetic variations of one layout, not three wireframe options.**

When you compare options at the wireframe stage, you want to test different **information architectures, navigation models, screen densities, and task flows**—not component styling. Corner radius belongs in high-fidelity visual design, search-bar width is spacing polish, and moving a button left-to-right is a minor placement tweak. By locking all three screens into *top bar + left filter rail + 3-column card grid*, they only tested a single hypothesis: that card-grid browsing is the right way to manage maintenance tickets.

A sharp acceptance test to give them is the **grey-box blur test**: if you turn everything into plain grey rectangles and blur out corner styles and minor button shifts, do the screen regions, primary container, density, and steps to complete a task actually change? If all three still read as *"filter on the left, cards in the middle, click a card to open it,"* it is one option.

**Short note you can send:**

> Thanks for putting these together. Right now, these three screens are styling and placement tweaks on the same structure (top bar + left filter rail + 3-column card grid) rather than distinct wireframe options—rounded vs. square corners and button position are decisions for later visual design, not low-fidelity exploration.
>
> Could you send back three genuinely different **structural** layouts in plain grayscale boxes, each optimizing for a different landlord workflow across reviewing tickets, assigning vendors, and tracking status? Please populate them with realistic data representing **40 active tickets** (including a few overdue/unassigned ones and long titles) so we can see how each structure handles real scanning and density—not just 6–9 sample cards. For each option, show two states: the default overview and the in-progress vendor-assignment state.

---

### 2. Three genuinely different structural wireframe models

Ask for these three models—they differ in screen layout, primary container, scanning density, and click flow:

| Dimension | 1. Split-Pane Triage Queue (Master–Detail) | 2. High-Density Data Table + Slide-Over Drawer | 3. Status-Driven Workflow Board (Kanban) |
| :--- | :--- | :--- | :--- |
| **Screen structure** | Slim top tabs + inline search/chips above a **2-pane split**: narrow scrollable ticket list (left, ~35–40%) and full ticket detail/action workspace (right, ~60–65%). No left filter rail. | Slim top KPI/status strip (clickable quick filters) + compact search/saved-view bar over a **full-width sortable table**. Ticket details open in a **right-side slide-over drawer** on click. | Full-width **horizontal lifecycle columns** (`New` → `Needs Vendor` → `Scheduled` → `In Progress` → `Waiting` → `Resolved`) with slim top filter pills and optional property swimlanes. Details open in a drawer/modal. |
| **Primary unit & density** | Compact list row paired with full single-ticket context (photos, thread, lease/unit notes, vendor match). | One terse row per ticket (ID, Property/Unit, Issue, Priority, Vendor, Status, Age/SLA, Cost). Fits ~20–25 tickets per screen. | Scannable summary cards grouped by stage with column counts at the top of each lane. |
| **Review → Assign → Track flow** | Click/arrow down the queue, inspect details side-by-side, assign vendor and update status in the right pane, immediately advance to the next ticket. | Sort/filter across the portfolio, **assign vendors and change statuses inline** (or in bulk via checkboxes); open the drawer only when you need photos, messages, or history. | Visually scan where work is piling up; drag cards between stages (prompting for vendor/date on transition) to move status forward. |
| **Biggest strength** | Fastest sequential processing of incoming requests without losing place or bouncing between pages. | Best portfolio-wide scannability, SLA/age comparison, sorting, and bulk actions. | Clearest spatial picture of stage bottlenecks and lifecycle progress. |
| **Main tradeoff** | Narrow left list hides comparative columns (vendor, SLA, cost), making portfolio oversight harder. | Less inviting for browsing rich tenant photos or reading long threads unless the drawer is wide. | Breaks down under high volume—columns scroll deep, sorting is imprecise, and bulk actions are awkward. |

---

### 3. Best starting model for 40 active tickets

Start with **Model 2: High-Density Data Table + Slide-Over Drawer.**

Why it wins specifically at **40 active tickets**:

* **A 3-column card grid (their original proposal) breaks down at 40 items.** That's ~14 rows of cards with weak vertical alignment—you can't scan straight down a column to spot which tickets have no vendor, which ones are oldest, or which property has five open leaks.
* **Kanban stretches too thin at 40 items.** Spreading 40 tickets across 5–6 lifecycle lanes stacks 7–10+ cards in active middle columns like *Scheduled* and *In Progress*, burying overdue tickets below the fold and forcing awkward scrolling inside narrow columns.
* **Split-Pane works best for triage, not oversight.** It's ideal when a landlord sits down to process 6 brand-new requests back-to-back, but at 40 *already-active* tickets, most visits start with scanning the whole portfolio (*"what's unassigned, what's overdue, what is my plumber currently holding?"*).
* **The Table + Drawer handles all three jobs on one screen.** All 40 tickets fit in roughly 1.5–2 screens of compact rows. Clicking a summary pill (`Unassigned: 6`, `Overdue: 4`) filters immediately; inline dropdowns let landlords assign a vendor or update status without opening every ticket (and checkboxes allow bulk actions when three tickets hit the same building); the slide-over drawer opens photos and message history only when needed—without losing your scroll or filter state.

**Smart low-cost enhancement to borrow from Model 1:** Keep the Table as the default starting view, and add `Prev / Next` (`J`/`K`) navigation inside the slide-over drawer. That gives landlords the fast "triage queue" feel when stepping through `Unassigned` tickets without building a separate layout for v1. (A Kanban view can always wait until user feedback proves landlords actually want a visual board toggle.)
