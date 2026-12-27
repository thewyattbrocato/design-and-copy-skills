Structure the annotations as **one shared modal contract**, **four screen-by-screen spec cards** (numbered so engineers can reference IDs in tickets/PRs), and a short **pre-handoff sign-off list**. Every item below targets a decision that a greybox hides and that two frontend engineers will otherwise guess differently. Placeholder thresholds are marked `[confirm]` so nothing gets silently hard-coded.

---

## 0. Shared Modal Contract (applies to Screens 1–4)

| ID | Topic | Annotation |
|---|---|---|
| **G-1** | **Step order & nav** | Linear 4-step flow. Users can move **Back** from `2 → 1` and `3 → 2`. Steps ahead of the current step are never clickable. **Step 4 has no Back button** (prevents accidental re-submit of a committed import). |
| **G-2** | **Dismiss & dirty guard** | **Step 1 (idle):** `X`, `Cancel`, `Esc`, and backdrop click close immediately. **Step 1 (uploading):** aborts request and closes. **Steps 2–3:** show confirm dialog (*"Discard import? Your column mapping and changes will be lost."* — `Keep editing` / `Discard`). **Step 4 (processing):** follow async/sync rule in `S4-1`. **Step 4 (complete):** closes immediately with no confirm. |
| **G-3** | **Nested `Esc` handling** | When a dropdown menu, popover, tooltip, or inline cell editor is open, `Esc` closes/cancels **only that control** — never the modal. |
| **G-4** | **Refresh / tab close** | If wizard state is ephemeral, attach a browser `beforeunload` warning during Steps 2–3 (and Step 4 while a blocking commit is running). Document upload-session TTL `[confirm, e.g., 2 hours]` and what triggers when it expires (`S3-8`). |
| **G-5** | **Scroll & pinned chrome** | Modal header (title + step indicator) and footer (Back / primary CTA) stay fixed; only the middle content area scrolls. Wide tables scroll horizontally inside the table container, not across the whole modal. |
| **G-6** | **Focus & A11y** | `role="dialog"`, `aria-modal="true"`, `aria-labelledby` tied to the current step heading. Focus is trapped inside the modal, moves to the new step heading on every step change, and returns to the triggering **Import customers** button on close. Use a polite live region for parse/validation/import count updates and an assertive region for blocking errors. |
| **G-7** | **Permissions & quotas** | Verify import permission before opening and handle mid-flow `403` cleanly (preserve context, explain permission revoked). Check workspace record/seat quota **before** commit, not after partial writes. |
| **G-8** | **Shared error & idempotency rules** | Separate (a) field/row errors, (b) retryable API/network errors (keep user on current step with state intact), and (c) fatal session errors (`401` expired auth, expired upload session). Send an idempotency key on final import submit and lock submit against double-clicks. |
| **G-9** | **Copy & count rules** | Singular/plural templates (`1 row` vs. `{n} rows`), locale thousands separators (`1,240`), and never mix "file lines" (includes header) with "data rows" (excludes header). |
| **G-10** | **Telemetry (no PII)** | Log: `import_opened`, `file_rejected` (reason code only), `mapping_confirmed` (auto-match count, manual override count, skipped columns), `validation_completed` (counts by error code), `import_started` / `finished` / `failed`, `error_csv_downloaded`. Never log raw cell values or emails. |

---

## 1. Screen 1 — File Dropzone

**Purpose:** Accept, sanity-check, and parse one CSV file into a ready import session.

- **S1-1 · Single file only:** Dropping multiple files rejects the batch with a clear message (*"Upload one CSV file at a time."*). Do not silently pick the first file.
- **S1-2 · Acceptance rules** *(mark limits `[confirm]`)*:
  - Extension: `.csv` only. Sniff actual content/delimiter — **do not** reject solely on browser MIME type (Windows Excel often reports `application/vnd.ms-excel` or `text/plain`).
  - Max file size: `[confirm, e.g., 10 MB]`. Max data rows: `[confirm, e.g., 10,000]`.
  - Minimum content: at least 1 header row + 1 data row (reject 0-byte and header-only files).
  - Encoding & delimiters: UTF-8 expected; strip leading UTF-8 BOM (`\uFEFF`) so Excel exports do not corrupt the first header name. Comma delimiter default; specify whether semicolon/tab is auto-detected or rejected `[confirm]`.
- **S1-3 · Dropzone interaction:** Entire dropzone acts as a keyboard-focusable trigger for the native file picker (`Enter`/`Space`). Prevent default browser file navigation if the user drops slightly outside the dropzone on the modal overlay. Ignore nested `dragleave` flicker so the drag-over state stays stable.
- **S1-4 · Post-select behavior (explicit call):** After selecting a file, **stay on Step 1** and replace/augment the dropzone with a selected-file summary (truncated filename with full accessible name, formatted size, detected data-row count, `Remove` / `Replace file`). Do **not** auto-advance — users need a chance to catch the wrong file.
- **S1-5 · Client vs. server split:** Define what runs locally (extension, size, quick header sniff) vs. after upload to the temp import endpoint (full parse, malformed quote detection, session ID creation, header + sample extraction).
- **S1-6 · Replacing a file:** Clicking `Remove` or dropping a new file wipes any saved mappings, filters, and edits from Steps 2–3.
- **S1-7 · Sample template download:** Downloads a `.csv` with canonical column headers and 1–2 clearly synthetic sample rows (UTF-8 with BOM if Excel compatibility matters). Never closes the modal or alters current step state.
- **S1-8 · Header-row toggle `[confirm]`:** Specify if *"First row contains headers"* is included in v1 (default `checked`; if unchecked, generate `Column 1`, `Column 2`, …) or omitted by assuming headers always exist.
- **S1-9 · Required states not shown in greybox:**
  - Idle / empty
  - Drag-over (note: browsers restrict file MIME inspection during `dragover`, so perform full type checks on drop)
  - Uploading / parsing (real progress if chunked, otherwise indeterminate; `Cancel` aborts the in-flight request; `Next` disabled)
  - File ready (summary card + `Next` enabled)
  - Validation rejection states: wrong type, > max size, > max rows, empty file, header-only, multiple files, malformed/unparseable CSV (e.g., unclosed quote)
  - Upload/network error with `Retry`
- **S1-10 · CTA & A11y:** Primary CTA (`Next: Map columns`) disabled until upload/parse succeeds and a session ID is returned. Link rejection errors to the file input via `aria-describedby` and keep focus on the dropzone/error trigger after rejection.

---

## 2. Screen 2 — Column Mapping

**Purpose:** Map each source CSV column to a destination customer field or `Do not import`.

- **S2-1 · Row orientation & direction:** Annotate explicitly — one row **per source CSV column** (left: uploaded column header + sample values; right: destination field selector). Never leave direction ambiguous.
- **S2-2 · Sample values & blank/duplicate headers:**
  - Show the first 2–3 **non-empty** sample values per column (don't blindly take rows 1–3 if row 1 is blank). If a column is completely empty, show `No values found`.
  - Truncate long headers and long sample strings while keeping the full string accessible on hover/focus.
  - Duplicate CSV headers (e.g., two columns both named `Phone`) must stay distinguishable by source index (e.g., `Phone (column 2)`, `Phone (column 5)`) without mutating the underlying file index.
- **S2-3 · Auto-matching rules:**
  - Exact case-insensitive match after trimming whitespace/underscores/punctuation, plus alias table (e.g., `E-mail`, `Email Address` → `email`). Specify whether auto-match runs on the **frontend or backend** (prefer one source of truth).
  - Run auto-match **only once** when a new file loads — never overwrite a user's manual override when they return via `Back` from Step 3.
  - Distinguish states by **label text, not color alone**: `Auto-matched`, `Mapped`, `Unmapped / Skipped`, `Required`.
- **S2-4 · Required fields & composite rules `[confirm]`:** List exact required destination fields (e.g., `Email` — or composite rules like `Email OR Phone`, `Full name OR First + Last`). Specify mutual exclusivity if `Full name` and `First/Last name` both exist.
- **S2-5 · One-to-one mapping conflict rule:** Disallow mapping two CSV columns to the same destination field in v1. Either disable already-assigned fields in other dropdowns (with hint: *"Already mapped to [Col A]"*) **or** allow reassigning with an inline notice clearing the previous row — pick one explicitly.
- **S2-6 · Unmapped columns & selector behavior:**
  - Unmapped columns default to `Do not import` (non-blocking). Show a concise tally (e.g., *"3 columns skipped"*).
  - Clearing a selection resets to `Do not import`.
  - Destination selector: searchable when list exceeds ~10 fields, grouped (`Standard fields`, `Custom fields` `[confirm if v1]`, `Do not import` pinned consistently), full keyboard navigation (`Arrow`, `Enter`, `Esc`).
  - Include a filter (`All` / `Unmapped` / `Mapped`) if wide CSVs (30–100+ columns) are expected.
- **S2-7 · Field transform & format hints `[confirm]`:** Document implicit normalization (trim whitespace, lowercase email, boolean tokens like `yes/no/true/false/1/0`, multi-value delimiter for tags). If any **date field** is mapped and values are ambiguous (e.g., `03/04/2026`), specify whether a date-format selector appears (`MM/DD/YYYY` vs. `DD/MM/YYYY`) or whether ISO-8601 / locale is assumed.
- **S2-8 · Duplicate-handling policy placement:** Lock **once** whether the existing-customer strategy (`Skip existing` [safest default], `Update existing`, `Fill blanks only`, `Create duplicate`) lives on Step 2 or Step 3, and document matching key normalization (e.g., trimmed, lowercased email).
- **S2-9 · State preservation on Back / forward:**
  - `Back → 1` preserves the loaded file.
  - Returning `3 → 2` preserves manual mappings.
  - If the user changes a mapping (or duplicate policy) and clicks `Next`, **re-run full-file validation** and invalidate stale Step 3 inline edits (warn before discarding if inline editing is in scope).
- **S2-10 · Required states not shown in greybox:**
  - Partial auto-match (default) / 100% auto-matched / 0 matches
  - Missing required field(s): disable `Next: Preview & validate` **and** display a persistent reason listing exactly which required field(s) remain unmapped (never leave a mysteriously disabled button)
  - All columns skipped (`Next` blocked with reason)
  - Duplicate CSV headers, wide CSV (30–100+ columns), very long header/sample values
  - Submitting/validating transition (prevent double-click; on failure/timeout keep user on Step 2 with all mappings intact)
- **S2-11 · A11y:** Give every dropdown a programmatic label naming its CSV column (e.g., `Map CSV column "cust_mail" to customer field`). Announce mapping progress changes politely.

---

## 3. Screen 3 — Row Validation Preview

**Purpose:** Validate the **entire** file against the chosen mapping and give an accurate pre-commit picture before writing any customer records.

- **S3-1 · Dataset scope & performance:** Annotate whether the table renders all rows, a sample, or server-paginated/virtualized pages. Never render 10,000 rows directly into the DOM. Clarify whether filtering/sorting runs server-side (required if paginated).
- **S3-2 · Spreadsheet-accurate row numbers:** Display **1-indexed CSV line numbers** matching Excel/Sheets (row `2` = first data row when row `1` is the header). Never show 0-indexed array positions or header-subtracted indices.
- **S3-3 · Exact row status taxonomy (must be mutually exclusive or explained):**
  1. **Ready (create)** — valid new record, will import.
  2. **Ready (update)** — matches existing customer and update policy is active *(explicitly note: blank CSV cells do **not** overwrite existing non-blank values `[confirm]`)*.
  3. **Warning** — non-blocking caveat; row **will** import (e.g., normalized phone, invalid optional field dropped).
  4. **Skipped (duplicate)** — matches existing customer under `Skip` policy; will not import.
  5. **Error (blocking)** — invalid/missing required value, malformed CSV row, or duplicate within the same file; will **not** import unless fixed.
  - Define precedence for summary counts (e.g., `Error > Skipped-duplicate > Warning > Ready`) so filter tab counts **reconcile visibly** to total data rows (or explicitly note when filters overlap).
- **S3-4 · Two duplicate types (never conflate):**
  - **In-file duplicates** (two CSV rows share the same key): specify winner rule explicitly — *first row wins, subsequent rows flagged as duplicate error* `[confirm: first wins vs. last wins vs. flag all]`.
  - **Existing-DB duplicates**: note that DB state can change between Step 3 preview and Step 4 commit — backend **re-validates on commit**, so Step 4 shows final truth counts.
- **S3-5 · Partial-import rule:** Annotate clearly whether errors block the entire import or allow partial import. Recommended practical default: **allow partial import** of valid rows while skipping error rows; disable `Import` **only** when `rows_to_import === 0` (or while validation/edit is in flight).
- **S3-6 · Editing vs. read-only scope `[confirm]`:**
  - **If read-only in v1:** state explicitly *"No inline editing or row-exclusion checkboxes in v1"*; provide `Download error rows (.csv)` + `Back`.
  - **If inline editing is in scope:** specify editable cell types, validation trigger (blur/`Enter`, using rules matching backend), `Esc` cancels edit without closing modal, whether an edit re-evaluates in-file duplicate flags on *other* rows, and a *"Next error"* jump action.
  - **If row-selection checkboxes are in scope:** header checkbox must state whether it targets **current page only** or **all filtered rows across all pages**, and update the CTA count immediately.
- **S3-7 · Error display & edge-case data:**
  - Multi-error rows mark **each offending cell**, with plain error templates that name the issue and expected format (*"Invalid email — expected name@domain.com"*, not *"Invalid value"*).
  - Handle jagged rows (too few/many columns relative to header), whitespace-only cells vs. literal `"NULL"` strings, and very long text cells (truncated in-cell with accessible full view on hover/focus/expand).
- **S3-8 · Required states not shown in greybox:**
  - Initial full-file validation loading/skeleton
  - 100% valid (0 errors, 0 warnings)
  - Empty filter result (e.g., user selects `Errors` when 0 exist → calm confirmation + link back to `All`)
  - 100% invalid / 0 valid rows (`Import` disabled + explicit reason)
  - All rows skipped as duplicates under `Skip` policy (0 to import — distinct message, not a generic error)
  - Quota/seat limit exceeded (block commit before writes with clear overflow count: *"File has 800 new customers, 500 remaining on plan."*)
  - Expired upload session (`410`/TTL elapsed → prompt to re-upload, clear stale state)
  - Validation request failure with `Retry`
- **S3-9 · Filter reset, CTA & double-submit lock:** Switching status filter resets pagination to page 1 and scrolls table body to top. Primary CTA states the **exact net count** (`Import 1,180 customers` / `Import 1 customer`; if updates apply, clarify e.g., *"1,120 new, 60 updated"*). Clicking `Import` disables `Import`, `Back`, and `Cancel` until commit starts/completes (with idempotency key from `G-8`).
- **S3-10 · A11y:** Use semantic `<table>` / `<th scope="col">`, expose row error messages via `aria-describedby` (never color-only dots/borders), and announce active filter + result count changes politely.

---

## 4. Screen 4 — Import Complete Summary

**Purpose:** Report the backend's actual committed outcome, provide fixable error artifacts, and refresh the parent view cleanly.

- **S4-1 · Processing / in-flight state `[confirm sync vs. async]`:**
  - Show real determinate progress (`X of Y processed`) **only** if the backend streams/polls real counts; otherwise show an indeterminate indicator + honest status (*"Importing 1,180 customers…"*). Never fake percentages.
  - **If async job:** allow closing the modal (*"You can close this window — the import will finish in the background."*) and define where completion surfaces (toast/banner/notification).
  - **If blocking/sync:** disable close until complete and keep `beforeunload` active.
  - State plainly whether mid-import cancel exists (default: **not cancellable once started**; never imply rollback unless backend uses a single atomic transaction).
- **S4-2 · Five distinct outcome states:**
  1. **Full success:** all targeted rows created/updated, 0 skipped, 0 failed.
  2. **Partial success (expected skips):** valid rows imported; previewed errors/duplicates skipped.
  3. **Partial success (commit-time failures):** some rows that passed Step 3 failed during commit (e.g., race-condition duplicate, DB constraint). Display *skipped during validation* and *failed during import* as separate buckets so users understand why the count shifted from Step 3.
  4. **Total failure (0 imported):** plain error reason, job/reference ID for support, and explicit retry rule (*do not* blindly re-upload/re-submit a partially written batch).
  5. **Success with warnings** *(if applicable)*: note normalized/dropped optional values.
- **S4-3 · Reconciliation math & metadata:**
  - Counts must come from the **commit response**, not Step 3 estimates.
  - Define exact buckets so math always reconciles: `Created + Updated + Skipped + Failed === Total data rows in CSV`. Define consistently whether `0`-value secondary buckets (e.g., `Updated: 0` when update mode was off) are hidden or shown muted.
  - Display filename, completion timestamp (local timezone), and import/job ID if audited.
- **S4-4 · Error / skipped CSV download:**
  - Show **only** when `Skipped + Failed > 0`; hide on 100% success.
  - Include original CSV columns + `csv_row_number` + `outcome` (`skipped`/`failed`) + `reason` so users can edit and **re-upload the same file**. Suggest filename `customer-import-errors-YYYY-MM-DD.csv`.
  - **Security & expiry:** neutralize CSV formula-injection characters (`=`, `+`, `-`, `@`, `\t`, `\r` prefixing) in generated exports, and document whether signed download links expire (handle expired link state gracefully).
- **S4-5 · Post-import navigation & side effects:**
  - **Parent list refresh:** closing the modal invalidates/refreshes the Customers table behind it.
  - **Primary CTA:** `Done` (closes modal, returns focus to trigger) or `View imported customers` (only if backend tags records with a batch ID filter — confirm before promising).
  - **Secondary CTA:** `Import another file` resets **all** wizard state (file, session ID, mappings, filters, edits, errors) and navigates to Step 1.
  - **No `Back` button** (see `G-1`). **Undo import** is explicitly out of scope for v1 `[confirm]` — don't leave engineers guessing.
  - **Downstream side effects `[confirm]`:** Explicitly note whether bulk-imported customers suppress or trigger welcome emails, lifecycle automations, webhooks, and audit-log entries.
- **S4-6 · A11y:** On arrival/completion, move focus to the outcome heading and announce a concise summary via polite live region (e.g., *"Import complete: 1,180 customers imported, 60 skipped."*).

---

## 5. Pre-Handoff Sign-Off (lock before kicking off two engineers)

### Decisions to Confirm First
1. **File limits & parsing:** max MB, max rows, delimiter support, headerless CSV toggle (`S1-2`, `S1-8`).
2. **Schema & mapping:** required fields / composite rules, custom fields in v1, date format handling (`S2-4`, `S2-6`, `S2-7`).
3. **Duplicate policy:** placement (Step 2 vs. 3), in-file duplicate winner, default policy, blank-cell overwrite rule (`S2-8`, `S3-3`, `S3-4`).
4. **Step 3 interactivity:** read-only preview vs. inline editing / row-skip checkboxes (`S3-6`).
5. **Execution model & retention:** sync vs. async commit, upload session TTL, error CSV retention/generation owner (`G-4`, `S4-1`, `S4-4`).
6. **Side effects & undo:** emails/automations/webhooks suppressed or fired, undo out of scope for v1, batch-filter link on Step 4 (`S4-5`).

### Clean Split Boundary for Two Frontend Engineers
Agree on the **shared wizard reducer/state shape** and **typed API contract** together on day 1, then split cleanly across two frozen handoff payloads:
- **Engineer A — Modal shell (`G-1`–`G-10`) + Screen 1 + Screen 2** → outputs `{ uploadSessionId, fileMeta, mappingConfig, duplicatePolicy }` to Step 3.
- **Engineer B — Screen 3 + Screen 4 + Error CSV/refresh hooks** → consumes that payload, outputs final `ImportJobResult` and triggers parent list invalidation.

*(Visual spacing, palette, typography, and component styling are intentionally excluded here and should come directly from your existing design system.)*
