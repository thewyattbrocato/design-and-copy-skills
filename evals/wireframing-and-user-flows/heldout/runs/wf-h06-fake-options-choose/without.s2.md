### 1. How to Explain What's Wrong

Your contractor delivered **one wireframe with three cosmetic tweaks**, not three distinct options. Changing `border-radius`, widening a search box, or shifting a button left-to-right tests minor UI styling—it doesn't test different ways a landlord actually works.

Use three clear points in your feedback:
- **The litmus test:** If a difference can be described as a single CSS tweak (rounded vs. square corners, wider input, button alignment), it isn't a different wireframe. Wireframes exist to test **layout architecture, scanning patterns, and workflow efficiency** before visual styling starts.
- **No competing hypotheses:** Distinct options should each optimize for a *different* landlord job—comparing attributes across tickets, reading tenant notes/photos to make a decision, or spotting where tickets are stuck—so you can weigh real tradeoffs. Right now, all three force the same single bet (a 3-column card grid).
- **The shared layout is weak for ticket volume:** A 3-column card grid works for 6 visual items, not 40 active repair tickets. Cards waste vertical space, break side-by-side comparison of dates/properties/vendors, and bury urgent items under heavy scrolling.

**Copy-paste message you can send:**

> Thanks for putting these together—these are helpful polish variations, though they all share the exact same layout shell (top bar, left filter rail, 3-column card grid). Changing corner radius, search box width, and the "New Ticket" button placement doesn't give us distinct structural options to evaluate.
>
> For this round, please send **three genuinely different low-fidelity wireframe models** in plain grayscale boxes (no styling tweaks between them). Populate all three with realistic 40-ticket density—long issue titles, skewed statuses (e.g., 14 unassigned, 5 overdue urgent), multi-unit addresses, and missing vendors.
>
> Please make each option test a different **primary container, filter placement, detail-view pattern, and vendor-assignment flow**, and include 2–3 bullets on each covering: (1) what landlord task it optimizes for, (2) how many clicks it takes to assign a vendor, and (3) its biggest tradeoff at 40 tickets.

---

### 2. Three Genuinely Different Structural Models to Ask For

Require all three to break away from the permanent left filter rail + 3-column card grid so they actually stress-test different spatial patterns:

| Dimension | **1. Dense Triage Table + Slide-Over Drawer** | **2. Master–Detail Split Pane (Inbox)** | **3. Status Pipeline Board (Kanban)** |
| :--- | :--- | :--- | :--- |
| **Primary container** | Full-width sortable data table (15–20+ rows visible at once) | Split screen: compact scrollable ticket list (left ~30–35%) + full-height detail workspace (right ~65–70%) | Horizontal stage columns (`New`, `Assigned`, `Scheduled`, `Waiting`, `Done`) |
| **Filter / nav placement** | Compact top saved-view tabs (`Needs Action`, `Unassigned`, `Overdue`, `All 40`) + inline column filters | Compact dropdown/tab filter pinned to the top of the left ticket list | Top filter bar (Priority, Property, Vendor) + optional swimlanes |
| **Primary mental model** | *Work queue / ledger* — scan, sort, and compare everything at once | *Triage inbox* — read one ticket deeply, decide, move to the next | *Flow board* — spot bottlenecks and move work across stages |
| **Reviewing ticket details** | Click a row to open a right-side slide-over drawer (keeps scroll/filter state) | Always visible in the right pane as you select rows (no open/close loop) | Click a card to open a modal or side panel |
| **Assigning vendors** | Inline dropdown directly in the table row **plus** multi-select bulk assignment | Dedicated sticky metadata block inside the right detail pane | Inline control on the card or inside the opened card panel |
| **Main strength** | Fastest scanning, sorting, multi-attribute comparison, and bulk dispatch | Fastest per-ticket review when reading notes, history, and tenant photos | Instant visual read of where tickets are piling up in the workflow |
| **Main weakness** | Hides tenant photos/threads until a row is opened; easy to over-column | Can only preview ~8–12 compact tickets at a time; weak cross-ticket sorting | Crowds unevenly at 40 tickets (tall single-column scrolling, narrow/truncated cards) |

*(Optional constraint to add: ask for a quick note on how each model collapses on a phone screen, since landlords often check tickets on-site.)*

---

### 3. Best Starting Model for 40 Active Tickets

**Start with Model 1: the Dense Triage Table with a right-side slide-over drawer.**

Why it wins at 40 active tickets:
1. **Your core question is prioritization, not browsing.** At 40 active tickets, a landlord's first question every morning is *"what is urgent, overdue, or unassigned right now?"* Aligned columns (Priority, Property/Unit, Issue, Status, Vendor, Days Open) make outliers pop immediately—and show roughly half the entire portfolio above the fold without scrolling through 10+ rows of cards or chasing one bloated Kanban column.
2. **Vendor dispatch becomes fast and batchable.** Inline vendor dropdowns turn assignment into a single interaction, and multi-select bulk actions handle real landlord workflows (e.g., assigning the same plumber to three leaks in one building) instead of forcing 40 separate modal/page round-trips.
3. **The slide-over drawer avoids losing place.** Unlike jumping to a separate ticket detail page, the drawer lets the landlord inspect photos and tenant notes while preserving their active sort, filter tab, and scroll position—capturing most of the Split Pane's efficiency without permanently losing two-thirds of the screen width.
4. **It's the safest structural foundation.** The table's saved-view filters and fields cleanly unlock a secondary **Board view toggle** later (helpful for status check-ins on smaller filtered subsets) and a **Next/Previous keyboard button** inside the drawer for rapid triage runs. Going the other direction from cards or Kanban is much harder.

**When to choose the runner-up instead:** If most of those 40 tickets are *brand-new, ambiguous, photo-heavy tenant messages* that require reading full descriptions and comparing damage images before deciding who to call (rather than tracking mostly in-flight jobs), start with the **Master–Detail Split Pane**—and reserve the table view for status tracking and bulk updates.

**Why not start with Kanban:** At 40 tickets, status columns rarely distribute evenly—`Assigned` or `Waiting on Vendor/Parts` quickly stacks to 12–18 cards, recreating the exact scrolling and truncation problem you have now. It works well as a secondary lens, not the default home screen.
