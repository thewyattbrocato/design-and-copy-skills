### 1. How to explain what’s wrong with the current options

The core issue is simple: **they gave you three cosmetic variations of one layout, not three structural options.**

- **Cosmetic vs. structural:** Corner radius (rounded vs. square), a slightly wider search bar, and moving a button left-to-right are UI polish decisions. They belong at the high-fidelity/design-system stage, not in wireframes.
- **Same mental model, same limits:** All three keep the exact same top bar + left filter rail + 3-column card grid, so you can’t compare how fast a landlord actually *triages, assigns, and tracks* work—only how the container looks.
- **The shared baseline is also a weak fit for 40 tickets:** A 3-column card grid stretches 40 active tickets into ~14 rows of tall cards. It wastes vertical space, prevents side-by-side comparison (you can’t scan straight down a column for *age*, *priority*, *unit*, or *unassigned*), and forces landlords to click in and out of cards just to assign vendors or read details.

**A good rule of thumb to share:** *“If you described each option out loud in one sentence, they should describe three different ways of doing the job—not three tweaks to the same grid.”*

#### Ready-to-send note to the contractor

> Thanks for putting these together. Right now, Options 1–3 are minor visual tweaks to the same layout (top bar + left rail + 3-column card grid), rather than three distinct structural options. Corner radius, search-box width, and button placement are fine-tuning details we’ll lock in later.
>
> For this next round, please keep wireframes strictly low-fidelity (grayscale, no styling polish) and give us **three different layout and workflow paradigms** built around a landlord managing ~40 active tickets—reviewing details/photos, assigning vendors, and tracking status. Each option should visibly change how tickets are arranged, opened, and acted on, and include one line stating what task it optimizes for and its main tradeoff.

---

### 2. Three genuinely different structural models to ask for

Ask for one wireframe of each paradigm below, using the **same realistic sample data** (including urgent/overdue items, unassigned tickets, multiple tickets at the same property, and long titles like *“Kitchen sink slow drain + leak under cabinet”*):

| Dimension | Model A: Data Table + Slide-Over Drawer | Model B: Split-Pane Inbox (Master-Detail) | Model C: Status-Column Kanban Board |
| :--- | :--- | :--- | :--- |
| **Core metaphor** | Operations spreadsheet / dispatch console | Email / helpdesk triage queue | Workflow pipeline board |
| **Primary layout** | Full-width compact rows + sortable columns; filter tabs/chips on top (no wide left rail); right slide-over drawer on row click | Fixed 2-pane layout: narrow scrollable ticket list on the left, persistent full ticket detail + activity on the right | Horizontal columns by status (*New → Assigned → Scheduled → In Progress → Waiting → Done*); compact cards inside |
| **Best at answering** | *“Which tickets are unassigned, overdue, or piled up on one vendor/property?”* | *“What does this tenant need, and what’s my next action on it?”* | *“Where are tickets getting stuck across our repair stages?”* |
| **Assigning vendors** | Inline dropdown directly in the row, plus multi-select bulk actions | Persistent vendor selector & scheduling controls inside the right detail pane | Quick-assign menu on the card or inside the detail modal/drawer |
| **Reviewing context (notes/photos)** | Slide-over drawer opens over the right edge without losing table scroll/sort | Already visible immediately on click (or up/down arrow key) | Click card to open modal/drawer |
| **Main tradeoff** | Slightly more open/close friction when reading lots of photo-heavy tenant threads | Weak cross-ticket scanning (harder to compare 40 tickets’ dates, vendors, or SLA side by side) | Columns get very tall and scroll independently once a stage holds 10–15+ tickets |

To make the comparison real, ask the contractor to annotate **two states per wireframe**: (1) the overview showing 40 active tickets, and (2) the exact interaction for **assigning a vendor to an urgent ticket**.

---

### 3. Best starting model for 40 active tickets

**Start with Model A: High-Density Sortable Data Table + Slide-Over Detail Drawer.**

At 40 active tickets, a landlord is past the threshold where cards or boards fit cleanly on a screen, yet still small enough to actively dispatch every ticket themselves. The table + drawer model handles all three core jobs better than the others:

1. **Instant overview:** At ~15–20 visible rows per screen, all 40 tickets fit in roughly two scrolls. Sorting by *Age/SLA*, *Priority*, or *Status* surfaces urgent or forgotten tickets immediately without opening anything.
2. **Low-friction vendor assignment:** Assigning a plumber or handyman happens **inline in the row**—no opening a card, waiting for a page load, clicking Save, and going back. Checkboxes also unlock bulk actions (e.g., sending three tickets from the same building to one vendor).
3. **Full context on demand:** Clicking a row opens a slide-over drawer for tenant notes, photos, status history, and messages while keeping the landlord’s filters, sort order, and scroll position intact. Adding **Previous / Next** buttons inside the drawer later gives you most of the Split-Pane Inbox’s sequential triage speed.

**When to pick a different default:**
- Choose **Model B (Split-Pane Inbox)** only if your landlords spend most of their time *reading long tenant threads and messaging back and forth* sequentially (like a dedicated support rep) rather than scanning portfolios and dispatching vendors.
- Treat **Model C (Kanban)** as an optional *secondary view toggle* later—not the default—useful during weekly status check-ins once filtered down to a single property or urgent subset.

**Practical guardrails to send with the brief:**
- Put a slim **summary/filter strip** above the table (*Needs Vendor · Overdue · Scheduled · Waiting on Parts/Tenant · All 40*) instead of a permanent left filter rail that eats horizontal width.
- Limit default table columns to the **6–7 fields needed to make a dispatch decision**: Priority/Age, Property & Unit, Issue Summary, Status, Assigned Vendor, and Scheduled/Last Updated. Keep everything else (tenant phone, photos, full description, history) in the drawer.
