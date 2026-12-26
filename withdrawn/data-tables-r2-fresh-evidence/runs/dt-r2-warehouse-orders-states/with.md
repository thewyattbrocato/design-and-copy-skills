# Incoming Purchase Orders: interaction and state spec

Items marked **[confirm]** are my assumptions, since your description didn't settle them.

**Assumed statuses [confirm]:** Open, On Hold, Packed, Shipped, Cancelled.

## 1. Sorting and header cues

**Sortable columns:** only Ship-By Date and Order Total (USD).

| Column | First click | Second click | Ties |
|---|---|---|---|
| Ship-By Date | Earliest first | Latest first | PO # ascending |
| Order Total (USD) | Highest first | Lowest first | PO # ascending |

- **Default:** Ship-By Date, earliest first.
- **One sort at a time.** Clicks alternate direction, with no unsorted third state.
- **Scope:** sorting applies to all matching orders, not only the visible page, and returns to page 1.
- **Missing values:** show "—" and sort last in both directions.
- **Persistence:** sort, filters, search and page are stored in the URL, so Back and shared links restore the view.

**Header cues**
- The whole header label is a button, with visible hover and focus styles.
- The active column has darker label text and a ▲ (ascending) or ▼ (descending) arrow.
- The inactive sortable column has a muted ↕. Other headers have no icon.
- Set `aria-sort` on the active `<th>` only.
- Button names describe the result, such as "Sort by order total, lowest first".
- The header row stays visible while scrolling.

**Cell formatting**
- Right-align Units and Order Total with tabular figures.
- Totals use two decimals and thousands separators, without a repeated "$".
- Dates read "Jan 4, 2027". Always include the year.
- Status is always a text label. Color is secondary.
- An Open order past its Ship-By Date shows "Overdue" beneath the date, based on the warehouse's local date **[confirm]**.

## 2. Row actions

Add a final, right-aligned **Actions** column with up to two visible buttons and a `⋯` menu. Actions are always visible, not hover-only.

| Status | Primary button | Secondary button | `⋯` menu |
|---|---|---|---|
| Open | Mark Packed | Print Packing Slip | Hold Order, divider, Cancel PO |
| On Hold | Release Hold | none | Cancel PO |
| Packed | none | Print Packing Slip | Hold Order, divider, Cancel PO |
| Shipped | none | Print Packing Slip | none |
| Cancelled | none | none | none |

**Release Hold** isn't in your list, but without it a held order has no way forward **[confirm]**. It returns the order to its previous status. The other availability rules also need **[confirm]**.

**Behavior**

| Action | Confirmation | On success |
|---|---|---|
| Print Packing Slip | None | Opens the printable slip; status is unchanged |
| Mark Packed | None | Status becomes Packed; toast with Undo **[confirm reversible]** |
| Hold Order | Dialog with required reason | Status becomes On Hold |
| Release Hold | None | Previous status returns |
| Cancel PO | Dialog with required reason | Status becomes Cancelled; no Undo |

- **Cancel dialog:** title "Cancel PO 10482?", showing retailer, units and total. Body: "This can't be undone." Buttons: **Keep PO** (default focus) and **Cancel PO** (destructive style).
- **While saving:** disable that row's actions and show progress on the control used ("Marking…"). Other rows stay usable. Change the status only after the server confirms.
- **After success:** keep the row in place even if it no longer matches the status filter. Remove it at the next filter, search, sort, page change or reload.
- **Failure:** keep the old status and show a persistent inline message: "PO 10482 wasn't marked packed. Retry."
- **Conflict:** if someone else changed the order, refresh the row and say "PO 10482 is now On Hold. Your change wasn't applied."
- **Accessibility:** include the PO # in control names ("More actions for PO 10482"). Return focus to the triggering control after a menu or dialog closes.

## 3. Table states

**Filtering and search**
- Warehouse and Status are multi-select filters **[confirm]**, defaulting to all.
- Search matches partial PO # or retailer name, ignores case, and runs 300 ms after typing stops.
- Search and filters combine. Changing either returns to page 1.
- Show "1–50 of 312 orders", with 50 per page **[confirm]**.
- Only the latest request may update the table, so a slow earlier response is ignored.

| State | When | What to show | Controls |
|---|---|---|---|
| **Empty** | The system has no incoming POs | "No incoming purchase orders yet. New POs will appear here." | Headers stay; search, filters and sorting disabled |
| **No matching results** | POs exist, but none match | "No orders match your search and filters." List the active criteria | **Clear search and filters**; all controls stay usable |
| **Initial loading** | No rows yet | Real headers and 10 skeleton rows; no count | Controls disabled |
| **Updating** | Filter, search, sort or page change | Dim the old rows, show a progress bar and "Updating…" | Search and filters stay usable; row actions disabled |
| **Initial load error** | First request fails | "We couldn't load purchase orders." | **Retry**; never show the empty message |
| **Update error** | Filter, search, sort or page request fails | "Couldn't update results. Showing your previous view." | **Retry** the requested view |
| **Refresh error** | Reload of the current view fails | Keep rows and show "Couldn't refresh. Data last updated 2:14 PM." | **Retry** |

After an update error, the controls keep what the user requested. The banner stays until a request succeeds, and the old rows are labeled with the criteria that produced them. Row actions remain available, subject to the conflict check.

Announce result counts and loading changes through a polite live region. Announce errors as alerts.

## Decisions needed before build
1. What are the real statuses, and which actions does each allow?
2. Can Mark Packed be undone, and does cancelling notify the retailer? If it does, the Cancel dialog should say so.
3. Who is allowed to hold or cancel? Hide actions a user never has permission to perform.
4. Do ops managers need bulk printing or packing? This spec covers single orders only.
