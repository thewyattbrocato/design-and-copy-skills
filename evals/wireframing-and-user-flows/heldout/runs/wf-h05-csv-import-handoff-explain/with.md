> **Boundary note:** These annotations define behavior, state transitions, data limits, and responsive stacking—not visual styling. Typography, colors, spacing scale, border treatments, and component skins come from the downstream design system / UI pass. Items marked **`[confirm]`** must be settled by product/backend before kickoff so both engineers build the same contract.

---

## Global Flow & Modal Contract (Applies to Screens 1–4)

```text
[1. Dropzone] --(valid CSV + "Continue")--> [2. Column Mapping]
      ^                                           |
      +---("Back" / "Replace file")---------------+--(required mapped + "Continue")--> [3. Validation Preview]
      |                                           ^                                           |
      |                                           +---------------("Back")--------------------+--(submit "Import X")--> [4. Summary]
      |                                                                                                                     |
      +-------------------------------("Import another file": full state reset)--------------------------------------------+
```

- **Entry & permission gate:** Only users with customer-create/import permission can open the modal. If permission is revoked mid-session or missing, show a blocked message explaining the required role instead of the dropzone.
- **Dismiss behavior (`X`, `Esc`, backdrop click):**
  - **Screen 1 (no file loaded):** closes immediately, no confirmation.
  - **Screen 1 (file loaded), Screen 2, or Screen 3:** opens a discard confirmation (`"Discard this import? Your file and column mappings will not be saved."`) with `Keep editing` / `Discard`.
  - **Screen 3 → 4 (active commit):** disable `Esc`/backdrop dismiss, or allow minimizing only if backend runs asynchronously **`[confirm]`**.
  - **Screen 4 (complete):** closes immediately and refreshes the underlying customer list in place so new records appear without a full page reload.
- **Draft state & navigation:**
  - `Back` from 3 → 2 keeps the file and all mappings intact.
  - `Back` from 2 → 1 keeps the loaded file and caches mappings; returning to 2 with the **same** file restores them. Selecting/replacing with a **new** file resets mappings.
  - No `Back` button on Screen 4 once a batch is committed (prevents accidental double-imports).
- **Duplicate submit protection:** Disable the primary CTA immediately on click during file parsing, validation, and final import submission. Send a client-generated idempotency key per import attempt **`[confirm with backend]`**.
- **Focus & keyboard behavior:** Move focus to the step heading (or error summary) on every step transition. Every dropzone, mapping selector, filter tab, and pagination control must be keyboard-operable.

---

## Screen 1 — File Dropzone

### Regions & Actions
- **Template link (`Download sample CSV`):** downloads a real example containing the exact required headers and 2–3 realistic rows (e.g., `Email`, `Company Name`, `Billing City`, `Phone`, `Account Owner`, `Customer ID`).
- **Dropzone / `Choose file`:** accepts a single file via drag-and-drop or file picker. If multiple files are dropped, reject all and display `"Upload one CSV file at a time."`
- **Selected-file summary (replaces empty dropzone prompt):** filename (truncate long names in the middle so `.csv` stays visible), file size, detected data-row count (excluding header), and `Remove` / `Replace file`.
- **Primary CTA (`Continue`):** disabled until one file passes client-side format/size checks and header parsing completes. (Do not auto-advance on drop; users need to confirm row count and catch the wrong file.)
- **Cancel:** follows global dismiss rule.

### State Matrix
| State | What appears | Recovery |
| --- | --- | --- |
| **Initial / empty** | Dropzone prompt, accepted format/size limits, `Download sample CSV` | Drop or browse file |
| **Drag-over (valid vs invalid file)** | Clear active drop state copy (`"Drop to upload"` / `"Only .csv files are supported"`) | Release or drag away |
| **Parsing / uploading** | Inline progress state on file area; `Continue` disabled | `Cancel upload` returns to initial state |
| **Unsupported type / unreadable** | Inline error: `"This file isn't a readable CSV. Save as .csv (UTF-8) and try again."` | Select another file |
| **Empty (0 bytes) or header-only (0 rows)** | Inline error distinguishing empty file vs missing data rows | `Download sample CSV` or upload another file |
| **Over size or row cap** | Inline error stating exact cap and actual file size/row count | Trim/split file and re-upload |
| **Network / upload failure** | Non-blaming error keeping the user on Screen 1 | `Retry` or pick another file |

### Data Bounds & Rules
- **File caps:** max file size and max data rows (e.g., 10 MB / 10,000 rows **`[confirm with backend]`**).
- **Parsing rules:** `.csv` only (confirm whether `.tsv` / `.xlsx` are explicitly rejected); UTF-8 with or without BOM; comma delimiter default (**`[confirm]`** semicolon/tab auto-detect); quoted values with embedded commas/newlines supported.
- **Header assumption:** first row is treated as column headers; note this in helper copy (confirm if a `"First row has headers"` toggle is needed on Screen 1 or 2).

### Responsive Stacking
- Keep primary dropzone / file summary above helper limits and `Download sample CSV`. On narrow screens, stack `Remove` / `Replace file` beneath the filename instead of side-by-side.

---

## Screen 2 — Column Mapping

### Regions & Actions
- **Status summary:** shows mapped required fields (e.g., `2 of 2 required fields mapped`) plus count of unmapped/ignored CSV columns.
- **Mapping rows (one per CSV column):**
  - Left side: CSV header label + 2–3 sample non-empty values from that column.
  - Right side: destination field dropdown defaulting to auto-match or `Do not import (ignore)`.
- **Auto-matching:** on load, match headers case-insensitively and ignoring punctuation/underscores (e.g., `email_address` → `Email`, `company` → `Company Name`). Visually distinguish auto-matched vs unmapped required fields vs manually changed fields.
- **Duplicate handling policy **`[confirm location & options]`**:** if users choose how to handle existing customers matching `Email` or `Customer ID` (`Skip existing`, `Update existing`, or `Create duplicate`), expose that single control here before validation runs.
- **Buttons:** `Back` (returns to Screen 1, caches draft) · `Continue` (runs validation pass → Screen 3).

### State Matrix
| State | What appears | Recovery |
| --- | --- | --- |
| **Loading schema / headers** | Skeleton or inline loader for mapping list; `Continue` disabled | Automatic transition on load |
| **Required field(s) unmapped** | Banner naming missing required fields; `Continue` disabled (**or** enabled and scrolls to first missing field on click—pick one **`[confirm]`**; disabling with a clear inline checklist avoids surprise jumps) | Map missing required field(s) |
| **Two CSV columns mapped to same destination** | Disallow silent overwrite: either disable already-assigned destinations in dropdown (marking which column uses it) or clear the prior mapping and show an inline notice | Reassign either column |
| **Duplicate CSV headers in file** | Disambiguate with column position (e.g., `Phone (Column 3)`, `Phone (Column 8)`) | Map or ignore individually |
| **Column with 100% empty sample values** | Show `— (no values in file)`; if mapped to a required field, warn inline before continuing | Switch mapping or replace file |
| **Searchable dropdown zero results** | `"No matching field for '<query>'"` with `Clear search` or `Ignore column` | Edit query / select ignore |
| **Validation / schema fetch failure** | Inline alert; **preserve all current mappings** | `Retry` |

### Data Bounds & Rules
- **Required vs optional fields:** explicitly list canonical destination schema and uniqueness key (e.g., `Email` or `Customer ID` **`[confirm with backend]`**).
- **Sample preview truncation:** cap sample cells to first 2–3 non-empty rows and truncate long values with full text accessible on hover/focus (never expand row height unpredictably for multi-line notes).
- **Large column count:** if the CSV has 50+ columns (max cap **`[confirm]`**), keep the mapping list independently scrollable inside the modal with the required-fields status and footer actions pinned.

### Responsive Stacking
- Collapse each mapping row vertically: **CSV header + sample values** on top, **Destination field selector** directly below. Keep the required-field status count and `Continue` action pinned at the bottom.

---

## Screen 3 — Row Validation Preview

### Regions & Actions
- **Whole-file summary strip:** counts calculated across the **entire file**, not just the rendered page: `Total rows` · `Ready to import` · `Warnings` (non-blocking) · `Errors` (blocking).
- **Filter tabs:** `All` · `Errors` · `Warnings` · `Ready` (showing counts on each tab).
- **Preview table:**
  - Columns: **CSV Row #** (matches original spreadsheet row number, where header = Row 1), **Status**, mapped fields, and **Issue details**.
  - Default sort: either **errors first** or **original CSV row order** (`[confirm]`; errors first reduces scrolling when fixing problems, while original order matches the user's spreadsheet).
  - Issue wording names the exact field and rule (e.g., `Row 47 · Email: "jane@acme" is not a valid email`, `Row 112 · Email: Duplicate of Row 19 in this file`, `Row 14 · Account Owner: "North Team" not found — field will import blank`).
- **v1 scope — read-only preview:** explicitly note that cells are **not inline-editable** in v1 **`[confirm with product]`**. Users fix issues by downloading the error CSV, editing in their spreadsheet, and replacing the file, or by clicking `Back` to fix a wrong mapping.
- **Error report link (`Download rows with errors`):** shown whenever `Errors > 0` or `Warnings > 0`; downloads CSV containing original row number, mapped/original values, and failure reason.
- **Buttons:** `Back` (to Screen 2, keeps mappings) · `Replace file` (to Screen 1, confirmation guard) · primary CTA (`Import [X] customers` or `Import [X] valid rows, skip [Y]` depending on partial-import rule **`[confirm]`**).

### State Matrix
| State | What appears | Recovery |
| --- | --- | --- |
| **Validating in progress** | Inline progress indicator (with processed count if server-side); `Import` disabled | `Cancel` returns to Screen 2 |
| **0 errors, 0 warnings** | Confirmation summary; `Import [N] customers` enabled | Click `Import` |
| **Mixed (valid + blocking errors)** | Summary states exact importable vs skipped count; primary CTA updates label dynamically (`Import [X] valid rows`) — **or** hard-blocks until 0 errors **`[confirm]`** | Import valid subset, `Download rows with errors`, or `Back` |
| **100% errors (0 valid rows)** | Plain explanation (`"No rows are ready to import."`); `Import` disabled | `Download rows with errors`, `Back` to mapping, or `Replace file` |
| **Filter zero results** | e.g., user opens `Errors` tab when 0 errors exist: `"No rows have errors."` | Link to `Show all rows` |
| **Validation timeout / server error** | Keep file + mappings intact; explain validation didn't finish | `Retry validation` or `Back` |
| **Stale preview / concurrent change** | Note that database uniqueness is re-checked at write time; conflicts discovered during commit appear as skipped/failed on Screen 4 | Download report on Screen 4 |

### Data Bounds & Rules
- **Validation execution:** define client-side vs server-side threshold **`[confirm with backend]`** (large files should not freeze the browser tab).
- **Pagination / windowing:** paginate or virtualize preview rows (e.g., 25–50 rows per page, never mount 10,000 DOM rows).
- **Truncation:** truncate long strings (addresses, notes) in table cells with full value revealed on hover/row expand so rows stay scannable.
- **Duplicate definitions:** clearly separate **within-file duplicates** (e.g., Row 19 and Row 112 share `alex@northstar.io`) from **already-in-database matches**.

### Responsive Stacking
- Keep summary counts, filter selector, and `Download rows with errors` above the row list. On narrow viewports, either allow horizontal scroll on the table with `Row #` + `Status` pinned, **or** collapse each row into stacked label/value pairs listing the failing field and reason first. Keep the primary `Import` button and dynamic count visible in the footer.

---

## Screen 4 — Import Complete Summary

### Regions & Actions
- **Outcome headline & reconciled counts:** counts must sum cleanly (`Total rows = Created + Updated + Skipped + Failed`). Never display a generic `"Import complete"` without calling out skipped or failed counts beside it.
- **Batch metadata:** filename, completion timestamp, uploader, and import batch ID (if supported by backend **`[confirm]`**).
- **Inline error/skip excerpt (only when skipped or failed > 0):** show at most the first 5–10 failed/skipped rows inline with `CSV Row #`, identifier (`Email` / `Company Name`), and reason; full list lives in the downloadable CSV.
- **Post-import actions (order by outcome):**
  - `View imported customers` (navigates to customer list filtered by this import batch **`[confirm]`**; hide if `Created + Updated = 0`).
  - `Download failed / skipped rows (.csv)` (only rendered when `Skipped + Failed > 0`; carries original row number + reason for easy re-upload).
  - `Import another file` (resets wizard cleanly to Screen 1).
  - `Done` (closes modal and refreshes current customer list).
- **No `Back` button.**

### State Matrix
| State | What appears | Recovery / Next action |
| --- | --- | --- |
| **Full success** | All target rows created/updated; no error excerpt or download button | `View imported customers` or `Done` |
| **Partial success** | Prominent callout distinguishing imported count from skipped/failed count; 5–10 row excerpt | `Download failed / skipped rows`, `View imported customers`, or `Done` |
| **Full failure / aborted** | Clear statement of `0 rows imported` (or exact count committed before halt — **must confirm rollback vs partial commit**) | `Download report`, `Retry import` (only if idempotent), or `Import another file` |
| **Async / still processing** | Shown if backend queues large files past timeout: `"Importing [M] of [N] rows. You can close this window—we'll notify you when finished."` | `Close` + link to import history / email notification **`[confirm]`** |

### Data Bounds & Rules
- **Inline preview cap:** max 5–10 failed rows inline; never render hundreds/thousands of failure rows inside the modal.
- **Download retention:** clarify how long the downloadable error CSV remains available if the user closes the modal and returns later **`[confirm with backend]`**.

### Responsive Stacking
- Outcome headline and reconciled count summary first, inline failure excerpt (if any) second, actions stacked below with the primary action first (`View imported customers` on success; `Download failed / skipped rows` on partial/full failure).

---

## Pre-Kickoff Decisions to Lock (`[confirm]` Checklist)

Resolve these six items before the two engineers split Screens 1–2 and 3–4:

1. **File & parsing caps:** max file size, max rows, max columns, allowed extensions (`.csv` only vs `.tsv`), and delimiter detection.
2. **Destination schema & match key:** exact required/optional fields and which field uniquely identifies an existing customer (`Email` vs `Customer ID`).
3. **Duplicate & partial-import policy:** skip vs update existing records; allow importing valid rows while skipping errors vs hard-blocking until 0 errors.
4. **Screen 3 edit scope & sort:** confirm read-only preview (no inline cell editing in v1) and default sort (`Errors first` vs `CSV row order`).
5. **Sync vs async threshold & transaction model:** row count where commit becomes a background job, and whether mid-batch write failures roll back all rows or leave prior rows committed.
6. **Batch metadata & list filtering:** whether backend returns a batch ID for `View imported customers` filtering and how long failed-row CSV exports remain downloadable.
