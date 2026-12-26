# Incoming Purchase Orders: Interaction and State Spec

**Assumptions to confirm:** statuses are **Open, Packed, On Hold, Cancelled**. Sorting, filtering, search and pagination (50 rows per page) run server-side. Ship-By is a date without a time, evaluated in the order's warehouse time zone.

## 0. Query behavior

- **Filters:** Warehouse and Status are multi-select and default to all. Values within a filter combine with OR; the two filters and search combine with AND.
- **Search:** case-insensitive partial match on PO # or retailer name. It runs 300 ms after typing stops, or immediately on Enter. Leading and trailing spaces are trimmed.
- **Persistence:** filters, search, sort and page are stored in the URL, so reload, Back and shared links restore the view.
- **Reset:** changing filters, search or sort returns to page 1.

## 1. Sorting

**Default:** Ship-By Date, earliest first, so the most urgent orders are on top.

Only **Ship-By Date** and **Order Total** are sortable, one at a time.

| Column | First click | Second click |
|---|---|---|
| Ship-By Date | Earliest first (ascending) | Latest first |
| Order Total (USD) | Highest first (descending) | Lowest first |

- Further clicks alternate direction. There is no unsorted state.
- Ties break by Ship-By ascending (when sorting by total), then PO # ascending, so pagination stays stable.
- Sort applies to the whole result set, not just the visible page.

**Header cues**
- The whole sortable header cell is a button with hover and focus styles.
- Active column: solid ▲ or ▼ and a heavier label.
- Inactive sortable column: muted ↕, always visible.
- Other headers have no icon, hover style or pointer cursor.
- The active header sets `aria-sort`. Tooltips name the next action, such as "Sort by latest ship date".

**Formatting**
- Units and Order Total are right-aligned with tabular numerals. Totals read `$12,480.00`.
- Dates read `Dec 28, 2026`.
- Open or On Hold orders past Ship-By show "Overdue" with an icon. Orders due today show "Due today". Neither relies on color alone.

## 2. Row actions

Each row has a pinned right-hand **Actions** column: one contextual button plus a **⋯** menu.

| Status | Visible button | ⋯ menu |
|---|---|---|
| Open | **Mark Packed** | Print Packing Slip, Hold Order, divider, Cancel PO… |
| Packed | **Print Packing Slip** | Hold Order, divider, Cancel PO… |
| On Hold | **Release Hold** | Print Packing Slip, divider, Cancel PO… |
| Cancelled | None | No menu; show "—" |

**Release Hold is an addition to your four actions.** Without it, held orders have no way back. It restores the status held before (Open or Packed).

- **Mark Packed:** applies immediately. Show a toast: "PO 10482 marked packed." Include Undo only if the backend can reverse it without side effects.
- **Print Packing Slip:** opens a print-ready view in a new tab. It does not change status.
- **Hold Order:** dialog with a required reason. The reason appears in a tooltip and in accessible text on the On Hold badge.
- **Cancel PO:** red text, last in the menu. The dialog shows PO #, retailer, units and total, and requires a reason. Buttons are **Keep PO** (default focus) and **Cancel PO** (destructive). Avoid a button labeled just "Cancel".

**While an action is saving**
- Disable that row's actions and show a spinner on the control used. Other rows stay usable.
- Update status only after the server confirms.
- If the row no longer matches the filters, keep it in place, marked with its new status, until the next query or refresh. This prevents rows from shifting under the pointer.

Clicking the PO # opens order details, if that screen exists. The rest of the row is not clickable.

## 3. Screen states

Title, search and filters stay in place in every state.

| State | Trigger | Display | Recovery |
|---|---|---|---|
| **Initial loading** | No data yet | Headers plus 10 skeleton rows; controls disabled | If over 10 s, add "Still loading…" and **Retry** |
| **Refetching** | Filter, search, sort or page change | Keep old rows dimmed with a progress bar; disable row actions; controls stay usable | Ignore responses from superseded requests |
| **Empty** | No POs exist and no search or filters are applied | "No incoming purchase orders yet. New retailer orders will appear here." | **Refresh** |
| **No matching results** | Search or filters return nothing | "No orders match your search and filters", listing what is applied | **Clear search** and **Clear filters**, each shown only when relevant |
| **Load error** | Initial or query request fails | "Couldn't load purchase orders." Remove rows that don't match the current controls | **Retry**, preserving all selections |
| **Refresh error** | Refreshing the same query fails | Keep rows; banner: "Couldn't refresh. Showing data from 2:14 PM." | **Retry**; actions stay enabled and are validated by the server |
| **No access** | 403 | "You don't have access to purchase orders." | No Retry |

**Action errors**
- **Failure:** the row keeps its old status. Show a persistent inline message: "Couldn't hold PO 10482. Try again." Dialogs stay open and keep the typed reason.
- **Conflict** (someone else changed the order): reload the row and say "PO 10482 was already cancelled. Your change wasn't applied." Include who made the change if available.
- **Timeout or unknown outcome:** say "Checking whether the change was saved…" and re-fetch the order before allowing a retry.

**Announcements:** result counts, loading completion and action successes use a polite live region. Errors use `role="alert"`. When a dialog or menu closes, focus returns to its trigger.

## Open questions

1. Are there other statuses, such as Shipped or Partially Packed?
2. Can a Packed order still be cancelled, and does that need a restock step or extra permission?
3. Do ops managers need bulk actions, especially printing packing slips? This spec excludes them.
4. How often should the list refresh on its own? This spec assumes manual refresh and refetch on query changes only.
