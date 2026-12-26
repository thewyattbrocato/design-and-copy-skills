# Incoming Purchase Orders: Interaction and State Spec

**Assumptions to confirm**
- Statuses are **Open, Packed, On Hold, Cancelled**.
- Filtering, search, sorting and pagination run server-side, 50 rows per page.
- Ship-By is a calendar date with no time, and "today" means the date at the order's warehouse.
- All users on this screen can perform all four actions.

## 1. Sorting and header cues

### Behavior
- **Default:** Ship-By Date, ascending (oldest first), so overdue and urgent orders lead.
- **Sortable columns:** Ship-By Date and Order Total only. One sort is active at a time.
- **First click:** Ship-By sorts ascending. Order Total sorts descending (largest first).
- **Later clicks:** toggle ascending and descending. There is no unsorted third state.
- **Tie-breaker:** PO # ascending, in both directions.
- **Scope:** sorting applies to the whole filtered set, returns to page 1, and keeps filters and search.
- **Persistence:** sort, filters, search and page live in the URL, so refresh, Back and shared links restore them.

### Header cues

| State | Cue |
|---|---|
| Active ascending | `Ship-By Date ↑`, stronger label weight, `aria-sort="ascending"` |
| Active descending | `Order Total (USD) ↓`, stronger label weight, `aria-sort="descending"` |
| Sortable, inactive | Muted `↕`, always visible |
| Not sortable | No icon, hover style or pointer cursor |

The whole header cell of a sortable column is a button that works with Enter and Space. Its tooltip names the next action, such as "Sort latest first."

### Cell formatting
- Units and Order Total are right-aligned with tabular numerals. Totals read `$12,480.00`.
- Ship-By reads `Jan 4, 2027`, always with the year.
- Open or On Hold orders past Ship-By show an **Overdue** label; those due today show **Due today**. Use text, not color alone.

## 2. Row actions

### Layout
A right-aligned **Actions** column, pinned during horizontal scroll: one primary button, one secondary button, then an overflow menu (`⋯`). Actions are always visible, not revealed on hover.

| Status | Primary | Secondary | Overflow |
|---|---|---|---|
| Open | Mark Packed | Print Packing Slip | Hold Order, divider, Cancel PO |
| Packed | Print Packing Slip | none | Hold Order, divider, Cancel PO |
| On Hold | Release Hold | none | Print Packing Slip, divider, Cancel PO |
| Cancelled | none | none | none |

**Release Hold is not in your action list.** Without it, a held order has no way out. It should return the order to its pre-hold status. If release happens elsewhere, remove it and leave On Hold rows with only the overflow menu.

### Action behavior

| Action | Confirmation | On success |
|---|---|---|
| Print Packing Slip | None | Opens a printable slip; status unchanged |
| Mark Packed | None | Status → Packed; toast with **Undo** (10 s) |
| Hold Order | Dialog with required reason | Status → On Hold; toast |
| Release Hold | None | Status restored; toast |
| Cancel PO | Dialog with required reason | Status → Cancelled; toast, no Undo |

- **Cancel dialog:** title "Cancel PO 10482?", showing retailer, units and total. Buttons are **Keep PO** (default focus) and **Cancel PO** (destructive style). Avoid a button labeled just "Cancel."
- **Pending:** show a spinner on the invoked control and disable that row's actions. Other rows stay usable. Change the status only after the server confirms.
- **Row position:** after an action, keep the row in place with its new status until the next filter, sort, page change or refresh, even if it no longer matches the filter. Show "No longer matches filters" on it.
- **Focus:** return to the row's primary action, or to the PO # if there is none.
- **Accessible names:** include the PO, such as "Mark PO 10482 packed."

## 3. Screen states

### Controls
- **Search:** matches PO # or retailer name, case-insensitive substring, 300 ms debounce.
- **Filters:** Warehouse and Status are multi-select. Values are OR within a filter and AND across filters and search.
- Any search or filter change returns to page 1.
- Show the result count, such as "128 purchase orders," and **Clear all** when anything is applied.

### States

| State | When | Display | Controls |
|---|---|---|---|
| Initial loading | No data yet | Headers plus 8 skeleton rows | Toolbar visible but disabled until filter options load |
| Updating | Search, filter, sort or page change | Keep previous rows, dimmed, with a progress bar; show after 300 ms | Search and filters stay usable; row actions disabled; latest request wins |
| Empty | No POs exist, nothing applied | "No incoming purchase orders yet." / "New orders will appear here." | **Refresh** |
| No matching results | Search or filters return zero | "No purchase orders match." List the applied terms and filters | **Clear search** and **Clear filters**, each shown only if applicable |
| Load error | Initial or query request fails | "Couldn't load purchase orders." Replace the rows, so old results aren't read as matching the new query | **Try again**; toolbar stays usable |
| Refresh error | Refresh of the same query fails | Keep rows; banner "Couldn't refresh. Showing data from 2:14 PM." | **Try again**; actions stay enabled, server validates them |
| Action error | An action fails | Row unchanged; persistent inline message "Couldn't mark PO 10482 packed." | **Retry**, **Dismiss** |
| Conflict | Order changed since it loaded | "PO 10482 was updated by someone else." Reload the row | User chooses again; never retry automatically |
| Unknown outcome | Action times out | "Checking status…", then re-fetch the order | If the re-fetch fails, keep its actions disabled and offer **Check again** |
| No access | 403 | "You don't have access to purchase orders." | No retry |
| Session expired | 401 | Sign-in prompt | Return to the same URL; don't replay the action |

Announce result counts, loading completion and toasts through a polite live region, and errors through an alert. Toasts with Undo pause their timer on hover or focus.

## Open questions for engineering and ops
1. Can a Packed order still be cancelled or held, or has it already left the warehouse workflow? Is there a Shipped status?
2. Can the backend reverse Mark Packed? If not, drop Undo and add a confirmation.
3. Does Cancel PO notify the retailer? If so, the dialog should say so.
4. Is bulk packing or slip printing needed? It's out of scope here.
