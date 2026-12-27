### Handoff boundary

Visual styling—color palette, spacing scale, typography tokens, icons, shadows, and pixel dimensions—comes from the design system and downstream UI pass. These annotations govern **triggers, state transitions, data bounds, recovery paths, and narrow-screen reading order** only.

Items tagged `[confirm]` require a quick decision with backend/product before build; everything else is ready to pin directly beside the wireframes.

---

### Flow & state transitions

```text
[Customers List] --("Import CSV", requires import permission)--> [Modal Open: 1. File Dropzone]
                                                                        |
                     (valid single .csv parsed; headers found) <--------+
                                |
                                v
                     [2. Column Mapping] <----("Back: Edit mapping", preserves edits)----+
                        |           |                                                    |
   ("Back: Replace      |           +--(all required fields uniquely mapped)             |
     file", confirms    |               v                                                |
     discard if edited) |     [3. Row Validation Preview] --(dry-run failed/expired)--> Retry inline (keep mappings)
                        |        |              |
                        |        | (0 valid)    | (≥1 valid; click "Import N rows")
                        |        v              v
                        |   Import disabled   [Importing / Async Hold]
                        |   (fix/re-upload)     |       |          |
                        |                 (all ok)  (partial)  (all failed)
                        v                       v       v          v
                  [1. Dropzone]           [4. Import Complete Summary]
                                             |-- "View imported customers" --> [Filtered Customers List]
                                             |-- "Import another file" ------> [1. Dropzone (fresh state)]
                                             |-- "Done / Close" -------------> [Customers List (refreshed)]
```

**Global modal rules (apply across Screens 1–4)**
- **G1. Permission gate:** Entry button is hidden or disabled with tooltip `"Requires Customer Import permission"` for unauthorized roles. If a deep link opens the modal without permission, show a blocked state explaining who can grant access—never render Screen 1.
- **G2. Dirty-state close guard (`Cancel`, `X`, `Esc`, backdrop click):**
  - Screen 1 (no file loaded): close immediately.
  - Screen 1 (file loaded), Screen 2, or Screen 3: prompt `"Discard this import? Your selected file and column mappings will be lost."` with `Keep editing` (default focus) and `Discard import`.
  - During active import submission: disable backdrop click and `Esc` (or follow async background rule in `4.2`).
  - Screen 4 (complete): close immediately without confirmation and refresh the underlying list.
- **G3. Step indicator navigation:** Completed steps are clickable to jump back without losing downstream state, *except* changing the source file on Screen 1 resets Screens 2–3. Screen 4 locks backward steps so users cannot re-submit a completed batch.
- **G4. Focus & announcements:** Opening the modal traps focus inside and lands on the modal heading. Step changes move focus to the new step heading and announce progress (e.g., `"Step 2 of 4: Map columns"`). Inline errors are programmatically linked to the offending control.
- **G5. Session/draft expiry:** If the parsed file or validation token expires while the user leaves the tab idle `[confirm TTL]`, preserve the current screen message with a single `Upload file again` action—do not silently fail on submit.

---

### Screen 1: File dropzone

**Triggers & transitions**
- **1.1** **Dropzone (`drag-and-drop` + `Browse files`):** Accepts one `.csv` file. Clicking `Browse files` opens the OS picker filtered to `.csv` (note: OS filters can be bypassed, so validate content/extension on selection too). Drag-over switches the zone into an active drop state.
- **1.2** **Download sample CSV:** Triggers a browser download of a real-header template (e.g., `email,first_name,last_name,company_name,phone,billing_state`) containing 1–2 realistic example rows (`elena@ridgewaydental.com`, `Ridgeway Dental Group`, `TX`). Does not advance or close the modal.
- **1.3** **Primary action (`Continue to mapping`):** Disabled until exactly one valid file finishes local/upload parsing. Clicking advances to Screen 2 with parsed headers and sample rows.
- **1.4** **Replace / remove file:** Once a file is attached, show filename, file size, and detected row count alongside a `Remove` / `Replace file` action. Removing returns Screen 1 to its initial empty dropzone.

**State matrix**
- **Initial / empty:** Shows dropzone prompt, accepted format summary (`.csv`, UTF-8, max size, max rows), and sample template link.
- **Parsing / uploading:** Replaces dropzone interior with progress indicator (indeterminate or byte/row %), shows `Cancel upload`, and disables `Continue`.
- **Invalid file errors (keep modal open, show inline message directly inside/below dropzone):**
  - Wrong type (e.g., `.xlsx`, `.pdf`, or renamed binary failing CSV parse): `"Only CSV files are supported. Save your spreadsheet as .csv and try again."`
  - Multiple files dropped: Reject all and show `"Upload one CSV file at a time."` (Or take none rather than silently picking the first.)
  - Over size or row cap: State exact limit and current count (e.g., `"This file has 14,820 rows. The maximum is 10,000 rows per import."`).
  - Empty (0-byte) file or header-only CSV (0 data rows): `"This file contains no customer rows to import."`
  - Corrupted/unreadable encoding: Plain error plus pointer to re-save as UTF-8 CSV.
  - **Existing valid file rule:** If a valid file is already attached and the user drops an invalid replacement, show the error and explicitly clarify whether the previous valid file stays selected (recommended: keep the prior valid file and dismissible error so work is not wiped).
- **Network/upload failure:** Keep the file reference visible with `Retry upload` and `Choose a different file`.

**Data bounds & edge cases**
- **1.5** Max file size and max row count `[confirm with backend]`.
- **1.6** Strip UTF-8 BOM silently; support CRLF and LF line endings; clarify supported delimiters (comma only vs auto-detect semicolon/tab `[confirm]`).
- **1.7** Long filenames (e.g., `Q4_Enterprise_Midwest_Customers_Final_Export_2026-12-26.csv`) truncate in the middle so the `.csv` extension stays visible, with full name available on hover/focus.

**Narrow-screen stacking order**
1. Step header & short instruction
2. File dropzone / attached file card (error message sits directly beneath it)
3. `Download sample CSV` + format limits list (collapses below the dropzone)
4. Footer actions: `Continue to mapping` above or pinned beside `Cancel`

---

### Screen 2: Column mapping

**Triggers & transitions**
- **2.1** **Auto-mapping on entry:** Match CSV headers to target customer fields case-insensitively and ignoring spaces/underscores (e.g., `"Work Email"` → `Email`, `"Company"` → `Company Name`) `[confirm alias list with backend]`. Unmatched columns default to `Do not import` (never silently guess low-confidence fields).
- **2.2** **Destination field selector (one per CSV column):** Dropdown lists grouped target fields (`Required`, `Optional`, plus `Do not import`). Selecting a destination already assigned to another column either disables that option with tooltip `"Already mapped to 'Billing Email'"` or swaps cleanly—pick one rule (disabling already-mapped options prevents accidental data loss).
- **2.3** **First row contains headers toggle:** Default `On`. Toggling `Off` treats row 1 as importable data, displays generic column labels (`Column A`, `Column B`…), and re-runs required-field validation.
- **2.4** **Sample preview column:** Show the first 2–3 **non-empty** sample values for each CSV column (e.g., `elena@ridgewaydental.com`, `omar@harborline.io`) so users can distinguish ambiguous headers like `"Contact"` vs `"Alt Contact"`. Note when all values in a column are blank (`"All rows empty"`).
- **2.5** **Primary action (`Validate rows`):** Disabled until every required field (e.g., `Email`) is mapped to a unique column. Show an inline summary beside the button when disabled (e.g., `"Map required field: Email"`).
- **2.6** **`Back` (`Replace file`):** Returns to Screen 1. If the user keeps the same file and moves forward, preserve manual edits; if they select a new file, warn `"Replacing this file will reset your column mappings."`

**State matrix**
- **Unmapped required field:** Field badge/counter stays highlighted; clicking disabled `Validate rows` (or an inline helper link) scrolls/focuses the summary warning.
- **Validation/schema fetch loading:** If target field definitions or saved mapping templates load asynchronously, show skeleton rows and disable dropdowns until ready; on failure, keep Screen 1 file attached and show `Retry`.
- **No matching headers (zero auto-maps):** Plain banner: `"No columns matched automatically. Match Email below to continue."` Do not look broken or blank.
- **System failure on advancing:** If server dry-run trigger fails, stay on Screen 2 with all mappings intact and offer `Retry`.

**Data bounds & edge cases**
- **2.7** Duplicate CSV headers (e.g., two columns both named `"Phone"`): Append positional disambiguator in the label (e.g., `"Phone (col 4)"`, `"Phone (col 9)"`) so each maps independently.
- **2.8** Wide files (30+ CSV columns): Show all mapped and unmapped columns with a compact filter toggle (`All` / `Mapped` / `Skipped`) or clear scroll boundary; do not silently drop trailing empty columns without indicating how many were skipped.
- **2.9** Long header strings (e.g., `Primary_Billing_Contact_Street_Address_Line_2`) and long sample values wrap or truncate cleanly without pushing the destination dropdown out of view; full text accessible on hover/focus.
- **2.10** Optional `Skip unmapped columns` count summary (e.g., `"4 of 12 columns will be imported; 8 skipped"`).

**Narrow-screen stacking order**
1. Step header + required-field status + `"First row contains headers"` toggle
2. Stacked mapping cards (one card per CSV column): header name → 2 sample values → target field dropdown (never force side-by-side horizontal table scrolling for primary controls)
3. Footer: `Validate rows` primary, `Back` secondary

---

### Screen 3: Row validation preview

**Triggers & transitions**
- **3.1** **Validation run on entry:** Runs full validation across *every* row in the file—not just the first screen of preview rows—before enabling import.
- **3.2** **Status summary & filter tabs (`All` / `Ready` / `Warnings` / `Errors`):** Each tab displays its exact count (`All (1,258)`, `Ready (1,222)`, `Warnings (18)`, `Errors (18)`). Clicking filters the table without losing selections or edits.
  - **Error (blocking):** Row will *not* be imported (e.g., invalid email `elena@ridgeway..com`, missing required field).
  - **Warning (non-blocking):** Row *will* be imported with an advisory (e.g., missing optional phone, auto-normalized `Texas` → `TX`).
- **3.3** **Duplicate handling rule** `[confirm fixed vs user-selectable with backend]`: Explicitly display how duplicate match keys (e.g., normalized lowercase `Email`) are treated—both **within the uploaded CSV** and **against existing customer records**: `Skip duplicates`, `Update existing`, or `Create anyway`. If selectable, changing the option re-runs counts and updates the summary button label before import.
- **3.4** **Error fix strategy** `[confirm read-only vs inline edit with product]`:
  - *If read-only:* Show exact per-row reason + `"Download error rows (CSV)"` so users fix in their spreadsheet and re-upload via `Back`.
  - *If inline editable:* Clicking an errored cell opens inline edit; blur/Enter re-validates that row, recalculates tab counts, and moves it out of `Errors` once valid. Disable `Import` while any row edit is actively saving.
- **3.5** **Primary action (`Import 1,240 customers`):** Label dynamically reflects the exact count of rows that will be imported (`Ready + Warnings`). Clicking locks the button to prevent double-submit and starts the import job.
- **3.6** **`Back` (`Edit mapping`):** Returns to Screen 2 with all manual mappings intact.

**State matrix**
- **Loading / validating:** Show skeleton table and progress bar (`"Validating 1,258 rows…"`), disable `Import`, offer `Cancel` (returns to Screen 2).
- **Zero results inside a filter:** e.g., `Errors (0)` selected → `"No rows have errors."` plus link `"View all rows"`.
- **All rows invalid (0 importable):** Disable `Import` button, show plain summary (`"0 rows are ready to import. Fix the 42 errors below or adjust your column mapping."`), surface `Download error rows (CSV)` and `Back to mapping` prominently.
- **Partial valid (some errors):** Explicitly tell the user what happens to bad rows right beside the CTA: `"18 rows with errors will be skipped."` Do not require a surprise second modal unless product specifically wants confirmation.
- **Validation timeout / server error:** Keep Screen 2 mappings intact; show plain failure alert with `Retry validation` and `Back to mapping`.

**Data bounds & edge cases**
- **3.7** **Original CSV row number:** Display a pinned `Row #` column reflecting the *actual spreadsheet row* (e.g., Row 14 when row 1 is headers) so users can locate errors in Excel/Sheets without doing offset math.
- **3.8** **Default ordering:** Either sort `Errors` first then `Warnings` then `Ready` (recommended for large files so issues aren't buried on page 40) or preserve CSV order with `Errors` tab highlighted—state the chosen default explicitly.
- **3.9** **Preview cap / pagination:** Do not mount 10,000 rows in the DOM. Paginate (e.g., 50 rows/page) or virtualize; if the preview table only shows the first N rows `[confirm cap with backend]`, state `"Showing 1–50 of 1,258 rows"` while confirming totals reflect the whole file.
- **3.10** **Long cell values & special characters:** Truncate long values (e.g., notes, addresses) with click/hover expand to inspect full text and exact offending character. Escape leading formula characters (`=`, `+`, `-`, `@`) when exporting error CSVs so spreadsheet apps don't execute them.
- **3.11** **Dynamic warning/error phrasing:** Error text names the column and reason specifically (e.g., `Email: missing "@" symbol` or `Row 94 duplicates Row 12 (omar@harborline.io)`), never generic `"Invalid row"`.

**Narrow-screen stacking order**
1. Step header + duplicate policy control (if shown)
2. Scrollable/wrapped filter chips with counts (`All`, `Ready`, `Warnings`, `Errors`)
3. Row cards prioritizing: `Row #`, status badge, primary identifier (`Email` / `Company Name`), and full inline error/warning message (secondary mapped columns collapse behind a `"Details"` expand toggle)
4. Sticky bottom bar: dynamic import count summary + `Import N customers` primary + `Back` secondary

---

### Screen 4: Import complete summary

**Triggers & transitions**
- **4.1** **Async transition (when import runs longer than instant threshold `[confirm]`):** Before rendering the summary, show a dedicated in-progress state (`"Importing row 420 of 1,240…"` or indeterminate bar + `Import ID`). Clearly choose one behavior for closing mid-import:
  - *Background job (recommended for large files):* Allow `"Close and notify me when finished"` with email/in-app toast link back to the summary.
  - *Blocking job:* Disable close/`Esc` until finished and state `"Keep this tab open until complete."`
- **4.2** **Summary counts:** Separate **Created**, **Updated** (if update mode exists), **Skipped (validation or duplicate)**, and **Failed (unexpected server error)** so the total always reconciles to the original CSV row count.
- **4.3** **Download failed/skipped rows (CSV):** Shown whenever `Skipped + Failed > 0`. Downloads original unedited row values plus appended `Status` and `Reason` columns. Clicking does **not** close the modal. Note download link retention TTL `[confirm with backend]`.
- **4.4** **Primary action (`View imported customers`):** Closes the modal and navigates to the Customers list pre-filtered to this import batch (e.g., by `import_id` tag/filter) so the user can immediately verify the result—not dropped into an unfiltered list. Hide or swap to `Done` when 0 rows were imported.
- **4.5** **Secondary action (`Import another file`):** Resets all state cleanly and returns to Screen 1.
- **4.6** **`Done` / `Close`:** Closes the modal and refreshes the underlying Customers list so newly imported rows appear immediately.

**State matrix**
- **Full success:** Headline `"1,258 customers imported"`, Created/Updated breakdown, `View imported customers` primary, `Import another file` secondary.
- **Partial success / partial failure:** Headline `"1,240 of 1,258 customers imported"`, distinct breakdown for pre-import skipped rows vs runtime failed rows, prominent `Download 18 unimported rows (CSV)`, `View 1,240 imported customers` primary.
- **Total failure (0 imported):** Plain explanation without blaming the user (`"Import could not finish—no customers were added."`), support reference `Import ID`, `Download error report` (if applicable), `Retry import` (if transient server error) or `Start new import`.
- **Idempotency / reload safety:** Refreshing the browser or re-clicking never re-runs the import; completed status displays cleanly. If a user submits a failed-rows CSV later via `Import another file`, it starts a fresh import ID.

**Data bounds & edge cases**
- **4.7** Large counts format with locale thousands separators (`10,000`, not `10000`).
- **4.8** Keep `Import ID` selectable/copyable in one click for support tickets on partial or total failures.
- **4.9** If a user has permission to import customers but *not* to view all imported records (e.g., territory-scoped reps), hide or adjust `"View imported customers"` scope note `[confirm]`.

**Narrow-screen stacking order**
1. Status headline + `Import ID` (when failed/partial)
2. Reconciled count tiles stacked 2-up or vertically (`Created`, `Updated`, `Skipped`, `Failed`)
3. `Download failed/skipped rows (CSV)` alert block (when count > 0)
4. `View imported customers` primary, `Import another file` secondary, `Done` tertiary

---

### Open decisions to lock before splitting build (`[confirm]`)

| Decision | Affects | Default if undecided |
| --- | --- | --- |
| Max file size & max row count per upload | Screen 1, Screen 3 | 10 MB / 10,000 rows |
| Delimiters beyond comma (semicolon/tab) | Screen 1 | Comma only (UTF-8) |
| Exact required vs optional customer fields & auto-map aliases | Screen 2 | `Email` required; alias table from backend |
| Fixed vs user-selectable duplicate policy (`Skip` / `Update` / `Create`) + match key | Screen 3, Screen 4 | User-selectable, default `Skip duplicates` on normalized `Email` |
| Inline cell editing vs read-only error download on Screen 3 | Screen 3 | Read-only + error CSV download for v1 |
| Sync vs async import threshold & background-close notification | Screen 4 | Background job above ~500 rows with email/toast |
| Draft/upload token TTL & failed-rows CSV retention window | Global, Screen 4 | 24-hour draft token; 7-day error CSV link |
| Post-import batch filter support & scoped-role visibility | Screen 4 | Filter Customers list by `import_id` tag |
