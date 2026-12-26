# Incoming Purchase Orders: Interaction and State Spec

Items marked **[confirm]** are my assumptions, collected at the end.

## 0. Query model

- Warehouse filter, status filter and search combine with AND. Sort applies to the whole matching set, not only the visible page.
- Warehouse and status are multi-select. The default is all warehouses and all statuses except Canceled. **[confirm]**
- Search is a case-insensitive partial match on PO # or retailer name. It trims whitespace and runs 300 ms after typing stops, or immediately on Enter.
- Pagination is 50 rows per page. Changing filters, search or sort returns to page 1. **[confirm]**
- Filters, search, sort and page are stored in the URL, so refresh, Back and shared links restore the view.
- Only the response to the latest query renders. Late responses are discarded.

## 1. Sorting

Only **Ship-By Date** and **Order Total (USD)** are sortable. One sort is active at a time.

| Column | First click | Second click |
|---|---|---|
| Ship-By Date | Ascending (earliest first) | Descending |
| Order Total (USD) | Descending (largest first) | Ascending |

- The default is Ship-By Date ascending.
- There is no unsorted third state.
- Ties break by PO # ascending. In Order Total sort, ties break by Ship-By Date ascending, then PO #.
- Missing values sort last in both directions and display as "—".

**Header cues**
- The whole header cell is a button.
- The active column shows a solid ↑ or ↓ and a heavier label. The inactive sortable column shows a muted ↕.
- Non-sortable headers have no icon, hover style or pointer cursor.
- Set `aria-sort` on the active column only. Announce changes, e.g. "Sorted by Order Total, highest first."

**Cell formatting**
- Order Total and Units are right-aligned with tabular numerals and thousands separators. Totals always show cents: `$12,480.00`.
- Dates read `Jan 4, 2027`, always with the year.
- For unshipped orders, a past date shows an "Overdue" label and today shows "Due today". Don't rely on color alone. Evaluate dates in the warehouse's local time zone. **[confirm]**

## 2. Row actions

Each row has, in a right-aligned Actions column pinned during horizontal scroll:

1. **Primary:** Mark Packed, as a bordered button.
2. **Secondary:** Print Packing Slip, as an icon button with a tooltip and an accessible name that includes the PO #.
3. **Overflow (⋯):** Hold Order, then a divider, then Cancel PO in destructive styling.

Availability by status **[confirm]**:

| Status | Mark Packed | Print Slip | Hold | Cancel |
|---|---|---|---|---|
| Open | Yes | Yes | Yes | Yes |
| On Hold | Replaced by **Release Hold** | No | No | Yes |
| Packed | No | Yes | Yes | Yes |
| Shipped | No | Yes | No | No |
| Canceled | No | No | No | No |

Unavailable actions are hidden. Keep the column width and icon positions fixed so controls don't shift between rows. Clicking an action never triggers any row-level navigation.

**Behavior**

| Action | Confirmation | On success |
|---|---|---|
| Print Packing Slip | None | Opens a printable PDF. Status does not change. |
| Mark Packed | None **[confirm]** | Toast: "PO 10482 marked packed." |
| Hold Order | Dialog with required reason | Status becomes On Hold. |
| Release Hold | None | Status returns to its pre-hold value. |
| Cancel PO | Dialog with required reason | Status becomes Canceled. |

- The Cancel dialog shows PO #, retailer, warehouse, units and total, and states "This can't be undone." **[confirm]** Buttons are **Keep PO** (default focus) and **Cancel PO**. Avoid a bare "Cancel" label.
- While a request is pending, show a spinner on the control and disable that row's actions. Other rows stay usable.
- Status changes only after the server confirms. No optimistic updates.
- The updated row stays in place, even if it no longer matches the filters, until the next refresh or query change. This prevents rows jumping under the cursor.
- When a dialog or menu closes, focus returns to its trigger.

## 3. Screen states

### Loading
| Case | Behavior |
|---|---|
| Initial load | Toolbar renders, filters disabled until their options arrive. Table shows headers and 10 skeleton rows. |
| Filter, search, sort or page change | Keep old rows dimmed with a progress bar above the table, and disable row actions. Controls stay usable. |
| Over 10 s | Add "Still loading…" with **Retry**. |

Show loading indicators only after 200 ms to avoid flicker.

### Empty (no POs exist)
- Heading: **No purchase orders yet**
- Body: "Incoming retailer POs will appear here."
- No Clear filters button.

### No matching results
- Heading: **No purchase orders match**
- Body names the active criteria: "No results for “acme” in Reno with status On Hold."
- Buttons: **Clear search** (if searching) and **Reset filters**, which restores the defaults.
- If only canceled POs exist, this state appears under the default filters, not Empty.

### Errors
| Case | Message and behavior |
|---|---|
| Initial load fails | "Couldn't load purchase orders." **Retry**. Never show the empty state. |
| Query change fails | Banner: "Couldn't update results. Showing your previous view." **Retry**. Old rows stay, labeled with their load time, with actions disabled. |
| Action fails | Persistent inline row message: "Couldn't mark PO 10482 packed." **Retry**. Status unchanged. |
| Action times out | "We couldn't confirm the change." Re-fetch the row before allowing another attempt. |
| Order changed by someone else | "PO 10482 changed since you loaded it. It's now On Hold." Update the row and don't apply the action. |
| Print fails or popup blocked | "Couldn't open the packing slip." Offer **Retry** or a direct link. |
| Session expired | Prompt sign-in, then restore the URL view. Don't replay the action. |
| No permission | "You don't have access to do that." Refresh the row's available actions. |

Failed dialog submissions keep the dialog open with the entered reason intact. Announce errors and toasts to screen readers.

## To confirm before handoff

1. **Statuses:** I assumed Open, On Hold, Packed, Shipped and Canceled.
2. **Release Hold:** it wasn't in your action list, but without it a held order has no way back.
3. **Reversibility:** can Cancel PO or Mark Packed be undone? If Mark Packed can't, consider adding a confirmation.
4. **Packed orders:** should hold and cancel be allowed, and does either require unpacking work?
5. **Defaults:** hiding Canceled, 50-row pages and warehouse-local dates.
6. **Permissions:** can every ops manager cancel, at any order value?
7. **Freshness:** is manual refresh enough, or should new POs appear automatically?
