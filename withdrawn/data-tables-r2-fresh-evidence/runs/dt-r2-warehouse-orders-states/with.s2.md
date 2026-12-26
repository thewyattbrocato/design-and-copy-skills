# Alder & Loom Wholesale: Incoming Purchase Orders, interaction and state spec

**Assumptions to confirm:** statuses are **New, On Hold, Packed, Shipped, Canceled**; results are paginated, so search, filter and sort run server-side.

## Table basics

| Column | Alignment | Format |
|---|---|---|
| PO # (row header) | Left | Link to order detail; never wraps |
| Retailer | Left | May wrap to two lines |
| Warehouse | Left | Name |
| Units | Right | `1,240` |
| Order Total (USD) | Right | `12,480.00`, no `$` in cells |
| Ship-By Date | Left | `Jan 4, 2027`, always with year |
| Status | Left | Text badge; color is secondary |
| Actions | Right | Header reads "Actions" |

Use tabular figures for numbers and dates, and show `—` for missing values. The header row stays visible on scroll.

## 1. Sorting and header cues

Only **Ship-By Date** and **Order Total** are sortable.

| Behavior | Ship-By Date | Order Total |
|---|---|---|
| First activation from another sort | Ascending (soonest first) | Descending (largest first) |
| Next activation | Toggles direction | Toggles direction |
| Missing values | Last in both directions | Last in both directions |
| Tie-breaker | PO # ascending | Ship-By ascending, then PO # |

- **Default:** Ship-By ascending. There is no third "unsorted" click.
- **Header control:** the label and icon form one button filling the header cell.
- **Active column:** stronger label and `▲` or `▼`, with `aria-sort` on its `<th>`.
- **Inactive sortable column:** muted `⇅`. Other headers have no icon or hover treatment.
- **Accessible names:** state the next result, such as "Order Total, sort largest first". Announce the applied sort in a polite live region.
- **Persistence:** sort, filters, search and page live in the URL, so Back and shared links restore them.
- **On change:** return to page 1 and keep focus on the control used.

**Filters and search**

- Warehouse and Status are multi-select. Selections combine with OR within a filter and AND across filters and search.
- Search matches partial PO # or retailer name, ignoring case, after a 300 ms pause.
- Active filters appear as removable chips with **Clear all**, which also clears search but keeps the sort.
- Show the range and count: "1–50 of 183 orders".

## 2. Row actions

Each row has one contextual button plus an overflow menu, both always visible:

`[Mark Packed]  [⋯]`

Menu order: **Print Packing Slip**, **Hold Order**, divider, **Cancel PO…** (destructive styling).

| Status | Visible button | Menu |
|---|---|---|
| New | Mark Packed | Print, Hold, Cancel |
| On Hold | Release Hold | Print, Cancel |
| Packed | Print Packing Slip | Hold, Cancel |
| Shipped | Print Packing Slip | None (omit `⋯`) |
| Canceled | None | None |

**Release Hold is not in your action list.** Without it, a held order has no way forward, so confirm that it exists. The eligibility rules above also need confirmation.

| Action | Interaction | Success |
|---|---|---|
| Print Packing Slip | Opens the print view; does not change status | No toast |
| Mark Packed | One click, with Undo for 10 s | Status becomes Packed |
| Hold Order | Dialog with optional reason | Status becomes On Hold |
| Release Hold | One click | Returns to the pre-hold status |
| Cancel PO | Dialog naming PO #, retailer, units and total; buttons **Keep PO** and **Cancel PO**; focus starts on Keep PO | Status becomes Canceled |

- If the system cannot reverse Mark Packed, replace Undo with a confirmation.
- While saving, disable that row's actions and show progress on the control. Change the status only after the server confirms.
- A row that no longer matches the filter stays in place, showing its new status, until the next filter, sort, page change or refresh. This avoids rows shifting under the pointer.
- The menu button is named "Actions for PO 10482". Menus and dialogs close on Escape and return focus to their trigger.
- Hit targets are at least 44 px.

## 3. Table states

| State | When | Content | Behavior |
|---|---|---|---|
| Empty | No POs exist in the user's scope | "No incoming purchase orders yet. New POs from retailers will appear here." | Keep headers; hide pagination; disable filters and search |
| No results | Filters or search match nothing | "No orders match your search and filters." **Clear all** | Keep controls and chips usable |
| Initial loading | First fetch | Real headers and 8 skeleton rows | Set `aria-busy`; announce "Loading orders" |
| Updating | Sort, filter, page or refresh | Keep old rows, dimmed, with a progress bar and "Updating…" | Disable row actions; ignore out-of-order responses |
| Load error | First fetch fails | "We couldn't load purchase orders." **Retry** | Never show the empty message |
| Update error | Later fetch fails | "Couldn't update. Showing results from 2:14 PM." **Retry** | Keep old rows; show which filters and sort they reflect |
| Action error | A save fails | "PO 10482 wasn't marked packed. Try again." | Keep the prior status; show the message at the row until dismissed |
| Conflict | Order changed elsewhere | "PO 10482 was updated by someone else. Status is now On Hold." | Refresh that row and its actions; do not retry automatically |
| Unknown outcome | A save times out | "Checking whether PO 10482 was updated…" | Re-read the order before allowing another attempt |

Errors are announced through a live region. If a print view fails to open, say so and offer **Retry**.

## Open questions

1. Are the statuses and eligibility rules right, including whether a Shipped PO can be canceled?
2. Who is allowed to cancel a PO?
3. Should overdue orders get a text "Overdue" label? I recommend it for New and On Hold orders past Ship-By, judged in the warehouse's time zone.
4. Do ops managers need bulk Print or Mark Packed? This spec covers individual orders only.
