# Incoming Purchase Orders: interaction and state spec

## 0. Assumptions to confirm

- **Statuses:** Open, On hold, Packed, Shipped, Cancelled.
- **Release Hold:** your action list has Hold Order but no way to undo it. This spec adds **Release Hold**, which restores the previous status.
- **Data handling:** filtering, search, sorting and pagination happen on the server, at 50 rows per page.
- **Dates:** Ship-By is a calendar date, judged in the warehouse's local time.

## 1. Sorting and headers

### Behavior

| Item | Rule |
|---|---|
| Sortable columns | Ship-By Date and Order Total (USD) only |
| Default | Ship-By Date, earliest first, so overdue orders are at the top |
| First activation | Ship-By: earliest first. Order Total: highest first |
| Next activations | Toggle ascending and descending; there is no unsorted state |
| Ties | PO # ascending, in both directions |
| Missing values | Last in both directions, shown as `—` |
| Scope | All matching orders, not only the current page |
| On change | Return to page 1 and keep filters and search |
| Persistence | Sort, filters, search and page are stored in the URL |

### Header cues

- The whole header label is a button.
- The active column shows `↑` or `↓`, stronger label weight and `aria-sort`.
- The inactive sortable column shows a muted `↕` on hover and keyboard focus. On touch screens it stays visible.
- The button's accessible name states the result, such as "Sort by Order Total, highest first".
- The header stays visible while scrolling.

### Columns

| Column | Alignment and format |
|---|---|
| PO # | Left, no wrap, links to order detail, row header |
| Retailer | Left, wraps to two lines |
| Warehouse | Left |
| Units | Right, tabular figures, `1,240` |
| Order Total (USD) | Right, tabular figures, `18,450.00` |
| Ship-By Date | Left, `Jan 5, 2027`; always include the year |
| Status | Left, icon and word; never color alone |
| Actions | Right, header visually hidden but read by screen readers |

An Open or On hold order past its Ship-By date gets an **Overdue** text label with an icon under the date.

### Filters and search

- **Filters:** Warehouse and Status are multi-selects. Values within one filter combine with OR; the two filters and search combine with AND.
- **Default view:** all warehouses, with Open, On hold and Packed selected. **Reset filters** returns to this view and clears search.
- **Search:** partial, case-insensitive match on PO # or retailer name, applied 300 ms after typing stops.
- **Count:** show "1–50 of 312 orders" and announce changes politely to screen readers.

## 2. Row actions

Each row has **one visible button** for the usual next step and a **⋯ menu** for the rest. Both are always visible, not revealed on hover.

| Status | Visible button | Menu, in order |
|---|---|---|
| Open | Mark Packed | Print Packing Slip, Hold Order, divider, Cancel PO |
| On hold | Release Hold | Print Packing Slip, divider, Cancel PO |
| Packed | Print Packing Slip | Hold Order, divider, Cancel PO |
| Shipped | Print Packing Slip | No menu |
| Cancelled | None | No menu |

The visible button uses a secondary (outlined) style, so 50 rows don't become a column of competing solid buttons. Cancel PO is last, in destructive styling, and never the visible button.

### Action behavior

| Action | Confirmation | On success |
|---|---|---|
| Print Packing Slip | None | Opens the print view; status doesn't change |
| Mark Packed | None | Status becomes Packed; toast with **Undo** for 10 s |
| Hold Order | None | Status becomes On hold; toast with **Undo** for 10 s |
| Release Hold | None | Previous status returns; toast |
| Cancel PO | Dialog | Status becomes Cancelled; toast, no Undo |

- **Cancel dialog:** title "Cancel PO 10482?", with retailer, units and total. Buttons are **Keep PO** (initial focus) and **Cancel PO**.
- **Pending:** disable that row's actions and show progress in the control used. Other rows stay usable. Change the status only after the server confirms.
- **Failure:** keep the old status and show an inline message under the row: "Couldn't mark PO 10482 packed. Retry."
- **Conflict:** if someone else changed the order, refresh the row and say "PO 10482 is now On hold. Your change wasn't applied."
- **No longer matches filters:** keep the updated row in place until the next filter, sort, page change or reload, so it doesn't vanish under the pointer.
- **Keyboard:** the menu opens with Enter or Space, moves with arrow keys, and closes with Escape, returning focus to ⋯. Accessible name: "Actions for PO 10482". Targets are about 44px.

## 3. Table states

Filters and search stay in place in every state. In empty, no-results and first-load error states, the message replaces the table body below the headers.

| State | Trigger | What shows | Way out |
|---|---|---|---|
| **Empty** | No POs exist at all | "No purchase orders yet. Incoming retailer orders will appear here." | None needed |
| **Nothing active** | POs exist, none in the default view | "No open, held or packed orders." | **Show all statuses** |
| **No results** | Search or changed filters match nothing | "No orders match 'harbor' with these filters." | **Reset filters**; also **Search all statuses and warehouses** if searching |
| **First load** | Nothing to show yet | Real headers and 8 skeleton rows; no count | Becomes error after 15 s |
| **Refetch** | Filter, search, sort or page change | Old rows dimmed with a progress bar; row actions disabled | Latest request wins |
| **First-load error** | Initial request fails | "Couldn't load purchase orders." | **Retry** |
| **Refetch error** | A later query fails | Keep old rows under a banner: "Couldn't update results. Showing the previous view." Header, filter and page controls show what was requested | **Retry** |
| **Stale** | Background refresh fails | Keep rows: "Last updated 2:14 PM. Refresh failed." | **Retry** |

- **Skeletons:** show them only if loading takes more than 300 ms; until then, leave the body blank.
- **Announcements:** loading, no-results and error messages use a live region. Errors never clear the user's filters or search.
- **Never show "empty" on failure:** a failed request must not read as "no orders".
