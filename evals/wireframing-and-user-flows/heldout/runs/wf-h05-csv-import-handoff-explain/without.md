To keep two frontend engineers from making conflicting assumptions, pin behavioral annotations beside the wireframes—not visual specs. Each tag below maps directly to a callout you can drop beside the matching greybox element.

### Annotation key
Use a short prefix so engineers can cite pins in PRs and Slack:
- **`G-*`** Shared modal shell · **`1-*`–`4-*`** Screen-specific pins
- Categories: **State** (variants & transitions), **Rule** (data & gating), **Edge** (failure/scale cases), **A11y** (keyboard & focus), **Copy** (intent, not final prose), **Non-goal** (explicitly don’t build)

---

### Global Modal Shell (`G-*`) — applies across all 4 screens

| Pin | Area | Annotation to place beside the wireframe |
| :--- | :--- | :--- |
| `G-1` | **Entry & permissions** | Who can open the modal (role/permission gate). Trigger button is preserved for focus return when the modal closes. |
| `G-2` | **Stepper behavior** | Display current step (`1–4`) with `aria-current="step"`. Completed steps are non-clickable—or clickable *only* backward via Back (state which). Forward jumping is always blocked. |
| `G-3` | **Close / Escape / backdrop** | `X`, `Esc`, and backdrop click share one handler: **no confirm** on empty Screen 1 or completed Screen 4; **confirm dialog** on Screen 1 (file loaded), Screen 2, and Screen 3 (*"Discard this import? Your file and mappings won’t be saved."*). During active commit, see `3-7`. |
| `G-4` | **Browser tab close** | Attach `beforeunload` warning only while a commit request is in flight on Screen 3→4 (not during idle mapping). |
| `G-5` | **Focus on step change** | Moving forward/back moves focus to the new step’s heading (`tabindex="-1"`) and announces the step + primary status via `aria-live="polite"`. Modal traps focus throughout. |
| `G-6` | **Back/Next state matrix** | **2 → 1:** Keep file selected. Replacing file resets manual mappings + clears Screen 3 validation. **3 → 2:** Preserve manual mappings and duplicate policy. **2 → 3 (re-entry):** Always re-run validation—never reuse stale preview results. **4 → 1 ("Import another"):** Full state reset. |
| `G-7` | **Browser drop safety** | Prevent default `dragover`/`drop` on the window while the modal is open so a near-miss drop doesn’t navigate the tab away to the raw CSV. |
| `G-8` | **Status semantics** | Every error, warning, required, and mapped indicator pairs text + icon (never color alone). |

---

### Screen 1: File Dropzone (`1-*`)

| Pin | Area | Annotation |
| :--- | :--- | :--- |
| `1-1` | **Accepted formats** | Single file only. Accept `.csv` (note whether `.tsv` or `.xlsx` are allowed; default: reject `.xlsx` with *"Save as CSV and upload again"* rather than failing silently). |
| `1-2` | **Limits (show up front)** | State max file size, max row count, and max column count visibly *before* upload (e.g., `Max 10 MB / 10,000 rows`). Exceeding any limit blocks parsing immediately with the actual vs. max number in the error. |
| `1-3` | **Parsing rules** | **UTF-8** (warn clearly if non-UTF-8 characters/replacement glyphs are detected). **Strip UTF-8 BOM** (`\uFEFF`) so the first header isn’t corrupted. Support `CRLF`/`LF` line endings, quoted fields with embedded commas/newlines, and auto-ignore trailing blank lines at EOF. Clarify whether delimiter is comma-only or auto-detected (`,` / `;` / `\t`). |
| `1-4` | **Header row assumption** | Assume row 1 is headers (note whether a *"First row contains headers"* toggle exists). Reject: 0-byte files, header-only files (0 data rows), and completely blank header cells (either error or auto-label `Column N`—pick one). Disambiguate duplicate CSV headers (e.g., `Email`, `Email (2)`) so mapping keys stay unique. |
| `1-5` | **Dropzone states** | Document all 6 states beside the box: **Empty**, **Drag-over active**, **Multiple files dropped** (reject all and ask for one, or take first + warn—pick one), **Parsing/uploading** (indeterminate/progress + Cancel), **File ready** (filename, file size, detected row count, **Replace** and **Remove** actions), **Error** (stays in dropzone with inline reason + retry/choose another). |
| `1-6` | **Parse vs. upload boundary** | Specify whether parsing happens client-side (for instant preview) or via server upload/signed URL. Either way, **do not persist customer records** until commit on Screen 3. |
| `1-7` | **Template download** | Link downloads a valid `.csv` with exact canonical headers, filename convention (e.g., `customer-import-template.csv`), and whether 1 sample row is included (note: if a sample row is included, warn users to delete it before uploading). |
| `1-8` | **Primary CTA & keyboard** | **Next: Map columns** is disabled until a file passes format, size, header, and row-count checks. **Cancel** closes immediately if empty. Dropzone wraps a real `<input type="file">`; `Enter`/`Space` opens the OS file picker. |
| `1-9` | **Non-goal** | No paste-from-clipboard box, no Google Sheets/URL import, no `.xlsx` conversion, no saved draft recovery after close. |

---

### Screen 2: Column Mapping (`2-*`)

| Pin | Area | Annotation |
| :--- | :--- | :--- |
| `2-1` | **Auto-match rules** | Match CSV headers to target customer fields on load: case-insensitive, trim whitespace, ignore `_`/`-`/spaces, plus an explicit alias map (e.g., `e-mail`, `email_address` → `Email`). Leave ambiguous matches **unmapped** rather than guessing silently. Label auto-matched vs. manually mapped fields if helpful. |
| `2-2` | **Target field inventory** | List every target field next to the screen: **Required** (e.g., `Email`), **Optional** (e.g., `First name`, `Company`, `Phone`, `Tags`), and whether **Custom fields** can be mapped to existing ones or created on the fly. Include **"Skip / Don’t import"** as an explicit option. |
| `2-3` | **Duplicate target mapping** | Define what happens if a user assigns two CSV columns to the same target field (e.g., `Email`). Pick one behavior: **(a)** disable already-assigned targets in other dropdowns (with hint *"Mapped to Column X"*), **(b)** show an inline conflict error blocking Next, or **(c)** steal the mapping and reset the prior row to *Skip*. |
| `2-4` | **Sample values** | Show first 2–3 **non-empty** values from each CSV column (not blindly rows 2–4, which may be blank). Truncate long values without breaking layout; if every row in a column is blank, show *"No values found"*. Treat phone numbers, ZIP codes, and IDs as strings so leading zeros aren’t stripped. |
| `2-5` | **Format & multi-value rules** | Pin expectations for ambiguous fields: date format selector (e.g., `MM/DD/YYYY` vs. `DD/MM/YYYY` vs. ISO) if dates exist; delimiter for multi-value cells like tags (`a,b` vs. `a;b`); name handling (`Full name` split rule, or separate fields only); boolean truthy values (`true/1/yes`). |
| `2-6` | **Duplicate-customer policy** | Explicitly annotate the matching key (e.g., `Email` or `External ID`) and behavior when a CSV row matches an existing customer: **Skip**, **Update existing**, or **Create duplicate**. If **Update** is offered, state the **blank-cell rule**: does an empty CSV cell *preserve* the existing value (recommended default) or *clear* it? |
| `2-7` | **Unmapped columns notice** | Show a live counter of mapped vs. required fields (e.g., *"1 of 1 required mapped · 3 columns skipped"*). Unmapped CSV columns do **not** block Next—just surface that they’ll be ignored. |
| `2-8` | **Gating & wide CSVs** | **Next: Preview & validate** is enabled only when all required fields are mapped and no duplicate-target conflict exists. If the CSV has many columns (e.g., 50+), specify whether the mapping table scrolls inside the modal with a sticky footer/header and whether target dropdowns are searchable. |
| `2-9` | **Keyboard & screen readers** | Mapping rows follow natural tab order (`Column dropdown → Sample preview → Next row`). Every dropdown has an accessible label naming its CSV column (e.g., *"Map CSV column 'Cust_Mail' to customer field"*). |
| `2-10` | **Non-goal** | No saved mapping templates, no formula/transform builder (e.g., regex, concatenate), no creating new schema fields mid-import (unless explicitly approved). |

---

### Screen 3: Row Validation Preview (`3-*`)

| Pin | Area | Annotation |
| :--- | :--- | :--- |
| `3-1` | **Validation source & states** | Specify **server dry-run** (recommended when checking existing DB duplicates) vs. client-side validation. Document **Loading** (skeleton/progress + Cancel back to Screen 2), **Timeout/Network error** (inline retry without losing Screen 2 mappings), and **Ready**. |
| `3-2` | **Row numbering** | Always show **spreadsheet row numbers** (header = Row `1`, first customer = Row `2`) so users can jump straight to the same row in Excel/Google Sheets. Keep this identical in the downloadable error CSV. |
| `3-3` | **Exact status taxonomy & math** | Define each badge so engineers don’t overlap counts:<br>• **Will create** (new valid row)<br>• **Will update** (matches existing DB record, update mode)<br>• **Warning** (imports, e.g., normalized phone or blank optional field)<br>• **Skipped / Duplicate** (intentional skip by policy—existing DB duplicate or intra-file duplicate)<br>• **Error** (blocking—will not import)<br>Enforce reconciliation: `Total data rows = Will create + Will update + Skipped + Errors` (no row counted twice). |
| `3-4` | **Intra-file duplicates** | Separate *"Already exists in workspace"* from *"Duplicate inside this CSV"*. State the tie-breaker for intra-file duplicates: **keep first & flag later rows**, **keep last**, or **flag all duplicates as errors**. |
| `3-5` | **Filters, sorting & empty tabs** | Specify filter tabs/pills (`All`, `Errors`, `Warnings`, `Ready`) with **counts from the full file**, not just the visible page. Define default sort (Errors first vs. original CSV order). Show a clear empty state per tab (e.g., *"No errors found—all rows are ready to import."*). |
| `3-6` | **Preview window vs. full dataset** | If the table shows only the first *N* rows (e.g., 100) or uses pagination/virtualization, label it explicitly (*"Showing 100 of 4,230 rows"*) and confirm **all summary counts and validation rules cover the entire file**. For cells with errors, show the raw value *and* specific reason (no generic *"Invalid row"*). Blank cells show a placeholder (e.g., `—`) distinct from the string `"null"`. |
| `3-7` | **Remediation & partial import** | Explicitly state: **(a)** Read-only preview vs. inline cell editing (default recommendation for v1: **read-only**, fix in source CSV or adjust mapping via Back). **(b)** **Partial import allowed?** Default: *"Skip X invalid rows and import Y valid rows"*—or strict all-or-nothing blocking if any error exists. **(c)** If inline editing *is* built, specify re-validation timing and warn if clicking Back discards edits. |
| `3-8` | **Pre-flight error CSV** | If users can download invalid rows here to fix offline, specify format: original columns + `_row_number` + `_error_reason`, and **sanitize formula-injection prefixes** (`=`, `+`, `-`, `@`, tab, CR) on export. |
| `3-9` | **Primary CTA & edge gating** | Label CTA with the live commit count (e.g., *"Import 1,420 customers"* or *"Skip 12 errors & import 1,408"*). **0 valid rows:** disable CTA and keep **Back** / **Upload different file** prominent. Specify any extra confirm step for high-risk runs (e.g., updating >500 existing records, or >25% error rate) and surface **irreversibility + side effects** (*"No undo · Triggers/suppresses welcome emails & webhooks"*). |
| `3-10` | **Commit transition & double-submit** | Disable CTA + show pending state immediately on click; send an **idempotency key** so retries/double-clicks never duplicate imports. Define threshold for **sync commit** (in-modal spinner/progress bar, block `X`/Esc or ask before closing) vs. **async background job** (close modal or transition to Screen 4 *"Processing in background"*). State honestly whether cancelling mid-run stops remaining rows or rolls back already-committed rows. |

---

### Screen 4: Import Complete Summary (`4-*`)

| Pin | Area | Annotation |
| :--- | :--- | :--- |
| `4-1` | **All 5 outcome variants** | Greyboxes usually show only the happy path. Annotate all states:<br>1. **Full success** (all rows created/updated, 0 failed)<br>2. **Partial success** (some committed, some skipped/failed—neutral factual copy, not celebratory confetti)<br>3. **Total failure** (0 committed, system or row failure—explain next step)<br>4. **Cancelled mid-run** (show exact committed count before stop)<br>5. **Still processing / handoff** (large imports: ID, status link, or notification promise if modal can close) |
| `4-2` | **Server-truth reconciliation** | Populate counts strictly from the **commit response**, never from Screen 3’s dry-run preview (concurrent edits or DB constraints can cause drift). Maintain: `Processed = Created + Updated + Skipped + Failed`, and explain if Screen 3 vs. Screen 4 differed (e.g., *"2 rows failed during save"*). |
| `4-3` | **Failed/skipped rows report** | Download CTA appears only when `Skipped + Failed > 0` (or separate buttons if intentional skips shouldn’t be mixed with hard errors). Same CSV spec as `3-8` (`_row_number` + `_error_reason` + formula-injection escaping). State whether the download link is client-generated or server-signed with an expiry window (e.g., *"Available for 7 days"*). |
| `4-4` | **CTA hierarchy & navigation** | Define primary + secondary actions explicitly: **Primary:** e.g., *"View imported customers"* (state whether it applies a batch/import-ID filter or opens the full list sorted newest-first). **Secondary:** *"Download error report"*, *"Import another file"* (resets completely to Screen 1), *"Done"* (closes modal). |
| `4-5` | **Background list refresh** | On commit completion (or modal close), invalidate/refresh the customer table behind the modal. Specify what happens to active filters, sort order, and pagination (keep filters and re-fetch, or show a toast with *"Refresh list"* if resetting would disrupt work). |
| `4-6` | **Rollback / undo honesty** | Explicitly state: **no undo in v1** (or, if rollback exists, specify time window, scope, and whether downstream emails/webhooks are reversible). This prevents engineers from inventing a fake "Undo" toast. |
| `4-7` | **Side-effect summary** | Confirm what fired on commit (e.g., welcome emails suppressed/sent, webhooks queued, audit-log entry written with importer name + timestamp + batch ID). |
| `4-8` | **Focus & closure** | Focus lands on the outcome heading so screen readers immediately hear the committed count. `Done`, `X`, `Esc`, and backdrop click close without confirmation and return focus to the entry trigger (or trigger destination if navigating to the filtered list). |
| `4-9` | **Non-goal** | No in-modal retry/edit loop for failed rows (users download the error CSV, fix it, and re-enter Screen 1). |

---

### Two-engineer handoff contract (split cleanly at Screen 2 → 3)

If **Engineer A** builds `Shell + Screens 1–2` and **Engineer B** builds `Screens 3–4`, lock these shared seams before writing code:

1. **Shared wizard state shape** (conceptual contract):
   - From A → B: `fileRef` (name, size, byte/row count, raw headers, sample rows or upload token), `columnMapping` (`csvHeader → targetField | null`), `formatOptions` (date format, delimiter, header flag), `duplicatePolicy` (`keyField`, `mode: skip|update|create`, `preserveBlanks: boolean`).
   - From B → Shell: `validationStatus` (`idle|loading|ready|error`), `commitStatus` (`idle|submitting|background|complete|partial|failed|cancelled`), `importBatchId`, `actualCounts`, `errorReportRef`.
2. **Shared utilities (build once, don’t duplicate)**: modal shell + close guard (`G-3`), spreadsheet row-number formatter (`Row 2+`), CSV export helper with formula-injection escaping (`3-8`/`4-3`), and step/outcome analytics events (`import_started`, `file_parsed`, `file_rejected`, `mapping_completed`, `validation_completed`, `import_committed`, `error_report_downloaded`).
3. **One owner for the API contract**: Agree with backend on whether `dry_run` and `commit` share the exact same error code enum and row-number base so Screen 3 and Screen 4 never show mismatched terminology.

---

### Open decisions to lock before kickoff

Leaving any of these blank beside the greybox forces engineers to guess:

| Decision | Recommended default | Owner |
| :--- | :--- | :--- |
| Max file size / row limit + sync vs. async commit cutoff | `10 MB / 10,000 rows`; async above `1,000` rows | Backend |
| Partial import (skip errors) vs. all-or-nothing | Skip errors and import valid rows | Product |
| Update-mode blank-cell behavior | Preserve existing value (don’t overwrite with blank) | Product |
| Intra-file duplicate tie-breaker | Keep first row, flag subsequent duplicates | Product |
| Inline cell editing on Screen 3 | Read-only in v1 (fix in CSV or Back to mapping) | Product / Design |
| Welcome emails / webhooks during bulk import | Suppressed by default, or explicit unchecked checkbox on Screen 3 | Product / Backend |
| Non-CSV upload (`.xlsx` / `.tsv`) | `.csv` only in v1 with explicit guidance | Product |
| Error CSV retention & location | Client-generated Blob for small sync runs; 7-day signed URL for async | Backend |

If you share your backend’s real limits (file/row caps, sync vs. async, and required customer fields), I can turn this into a filled-in copy-paste table ready to drop directly beside each wireframe frame.
