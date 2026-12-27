**Styling boundary note:** These annotations define behavior, state, copy rules, data bounds, and failure recovery only. Visual styling (palette, spacing scale, type tokens, radii, elevation, and component skins) comes from the downstream design system and UI pass—not the greybox wireframe boxes.

---

### Flow map & cross-modal contract (`G-*`)

```text
[Customers List: "Import CSV"]
   |
   v
[1. Dropzone] --(valid CSV parsed)--> [2. Column Mapping]
   ^   |                                 ^   |
   |   +--(replace file)-----------------+   +--(required mapped, no conflicts)--> [3. Validation Preview]
   |                                         |                                         ^   |
   +<----------------(Back: keeps file)------+                                         |   +--(Import valid rows)--> [Processing]
   |                                         +<--(Back: keeps mapping)-----------------+                                |
   |                                                                                                                    +--(<= sync threshold)--> [4. Import Summary]
   |                                                                                                                    +--(> sync threshold)---> [4B. Background Processing] -> [4. Summary]
   |                                                                                                                    +--(commit failure)------> [3. Preview or 4. Total Failure]
   |
   +<--(Import another CSV: resets all state)---------------------------------------------------------------------------+
```

* **G-1 | Entry & permission gate:** Only users with `customers:import` see or can trigger the modal. If permissions are revoked while the modal is open, block the next API action with an inline permission error and keep the user's current state intact rather than auto-closing.
* **G-2 | Stepper navigation:** Steps ahead of the current step are disabled. Clicking a completed step behaves identically to `Back` (preserves prior file and mappings unless the user actively replaces the file in Screen 1).
* **G-3 | Dismiss / Cancel guard (`X`, `Cancel`, `Esc`, backdrop click):**
  * **Screen 1 (no file attached) & Screen 4 (complete):** Close immediately without confirmation.
  * **Screen 1 (file attached), Screen 2, Screen 3:** Show a confirm-discard dialog (`Discard this import?` / `Keep editing` / `Discard`) so accidental `Esc` or backdrop clicks do not wipe mapping work.
  * **While importing/processing:** Do not allow silent discard. Either block backdrop/`Esc` during synchronous writes, or clearly allow closing while noting the server job continues in the background (see `S4-1`).
* **G-4 | Focus & keyboard:** Trap focus inside the modal; return focus to the `Import CSV` trigger on close. `Enter` submits only when the primary action is enabled and focus is not inside a dropdown, textarea, or secondary link.
* **G-5 | Double-submit protection:** Disable the primary action immediately on submit (`Uploading...`, `Validating...`, `Importing...`) and attach an idempotency key per import attempt `[confirm idempotency contract with backend]`.

---

### Screen 1: File dropzone (`S1-*`)

**Triggers & transitions**
* **S1-1 | File drop / browse:** Single-file selection only. Dragging multiple files rejects the drop with inline guidance (`Upload one CSV file at a time`) without clearing an already-attached valid file.
* **S1-2 | Download sample template:** Triggers a direct download of a template CSV matching the current customer schema (headers plus one realistic example row, e.g., `dana.morales@northwind-supply.com`). Does not navigate away or close the modal.
* **S1-3 | Replace / remove file:** Clicking `Remove` or dropping a new valid file replaces the active file. If the user previously mapped columns in Screen 2, warn before replacing (`Replacing this file resets your column mapping`).
* **S1-4 | Continue (`Map columns`):** Disabled until exactly one valid, parsed, non-empty file is attached. Clicking moves to Screen 2.

**State matrix**

| State | Behavior shown | Recovery path |
| --- | --- | --- |
| **Initial / empty** | Dropzone prompt, accepted format/size limits, and `Download template CSV` link. `Map columns` disabled. | Click browse or drop file. |
| **Uploading / parsing** | Inline progress bar with filename, size, and `Cancel upload` control. Primary action disabled. | `Cancel upload` aborts request and returns to Initial. |
| **File ready** | Shows filename, size, detected row count (excluding header), encoding notice if normalized, and `Remove` / `Replace`. | Advance to Screen 2 or replace file. |
| **Unsupported type** | Reject non-CSV extensions/MIME types (`.xlsx`, `.numbers`, `.json`) inline beside the dropzone. | Pick a `.csv` file; keep dropzone active. |
| **Empty or header-only** | Distinguish `0 bytes` (`This file is empty`) from header-only (`No customer rows found under the header row`). | Upload a file with at least one data row. |
| **Malformed CSV** | Unclosed quotes, binary content, or broken encoding that prevents parsing. Show plain reason and failing line number if known. | Fix file and re-upload. |
| **Network / server error** | Plain message (`Upload failed. Try again.`) keeping the selected file reference so the user does not have to re-browse. | `Retry upload` or pick a different file. |

**Data bounds & truncation**
* **S1-5 | File & parse limits:** Document exact caps beside the dropzone: max file size, max data rows, UTF-8 handling (auto-strip UTF-8 BOM), and supported delimiters (comma by default; clarify semicolon/tab auto-detection) `[confirm max file size, max rows, and delimiters with backend]`.
* **S1-6 | Long filenames:** Truncate long filenames in the middle so the `.csv` extension remains visible; expose the full name on hover/focus.

**Narrow-screen stacking**
* Dropzone fills full width; requirements list and template download link sit directly below it. Footer stacks primary `Map columns` above `Cancel`.

---

### Screen 2: Column mapping (`S2-*`)

**Triggers & transitions**
* **S2-1 | Auto-mapping rules:** On entry, pre-map CSV headers using case-insensitive, whitespace/punctuation-trimmed matching plus approved aliases (e.g., `E-mail`, `billing_email` -> `Email`) `[confirm alias dictionary with backend]`. Visually distinguish `Auto-matched`, `Manually mapped`, and `Unmapped / Ignored`.
* **S2-2 | Header-row toggle:** If v1 supports headerless files, toggling `First row contains column headers` re-runs column labels and sample preview; confirm before wiping manual overrides. If headerless files are unsupported, remove the toggle and explicitly note `Row 1 must contain column headers` in Screen 1.
* **S2-3 | Duplicate destination prevention:** Each customer field can be mapped once. When a target field is already assigned to another column, either disable that option in other dropdowns with its current source (`Already mapped to "billing_email"`) or allow switching with an inline conflict state—pick one rule so both engineers implement it identically (recommended: keep selectable, mark duplicate rows with an inline conflict error, and disable submit so users can reassign without unmapping first).
* **S2-4 | Unmapped columns:** Extra CSV columns default to `Ignore this column`. Display a live summary line (`6 mapped · 2 required complete · 3 ignored`) so nothing appears silently dropped.
* **S2-5 | Back / Next:** `Back` returns to Screen 1 keeping the uploaded file. `Validate rows` stays disabled until every required field is mapped and zero duplicate-target conflicts exist; clicking submits mapping and enters Screen 3.

**State matrix**

| State | Behavior shown | Recovery path |
| --- | --- | --- |
| **Loading schema / headers** | Skeleton rows while fetching destination field list or server-parsed headers. Footer CTA disabled. | Show inline error + `Retry` if schema fetch fails; keep uploaded file. |
| **Missing required field** | Inline prompt listing unmapped required fields (e.g., `Email` or `Account name` `[confirm required key with backend]`). | Select a source column or return to Screen 1 to replace file. |
| **Mapping conflict** | Both rows targeting the same customer field display inline conflict text (`Email is mapped twice`). | Reassign one column to another field or `Ignore`. |
| **Format hint / ambiguity** | When mapped values look ambiguous (e.g., `03/04/2026` dates, non-E.164 phones, multi-value `tags`), show inline note of how values will be parsed (e.g., `MM/DD/YYYY` or `;`-separated tags) `[confirm parsing rules with backend]`. | Confirm format selector if offered, or adjust source CSV. |
| **Custom fields / unmapped note** | Clearly state whether creating new custom fields from this modal is out of scope in v1 `[confirm with backend]`. | Leave unmapped as `Ignore`. |

**Data bounds & truncation**
* **S2-6 | Sample values:** Show the first 3 **non-empty** values per CSV column (do not show blank rows just because row 2 is empty). If a column is 100% blank, display `No sample values in first 100 rows` rather than an empty box. Truncate long values (e.g., multi-sentence notes) with full text accessible on hover/focus.
* **S2-7 | Wide CSVs & long headers:** Wrap or clamp long header names without pushing the target dropdown off-row. Keep the modal header, summary counts, and footer actions pinned while the mapping list scrolls internally (test with 40+ CSV columns).

**Narrow-screen stacking**
* Each mapping row stacks vertically: source column name + sample values -> target field selector -> status/conflict message. Footer stacks `Validate rows` above `Back`.

---

### Screen 3: Row validation preview (`S3-*`)

**Triggers & transitions**
* **S3-1 | Row numbering:** Always display the **original CSV line number** (1-indexed including header, so the first data row is `Row 2`) so errors match what users see in Excel/Sheets.
* **S3-2 | Filter tabs & counts:** Tabs for `All`, `Valid`, `Warnings` (if non-blocking warnings exist), and `Errors` (blocking). Counts always reflect the **entire file**, never just the currently loaded page.
* **S3-3 | Duplicate resolution policy:** Explicitly specify the behavior (radio/toggle or fixed rule) for both duplicate types `[confirm policy with backend]`:
  * **Matches existing customer** (e.g., by `email` or `external_id`): `Skip existing` vs `Update non-empty fields` vs `Overwrite all mapped fields`.
  * **Duplicate within the same CSV** (e.g., Row 14 and Row 89 share `dana.morales@northwind-supply.com`): `Keep first`, `Keep last`, or `Flag both as errors`.
* **S3-4 | Editability & error export:** State plainly that table cells are **read-only** in v1 (to fix rows, download errors, edit CSV, and re-upload — or go `Back` to fix a wrong mapping). `Download error rows (.csv)` exports only failing rows plus `original_row_number` and `error_reason` columns.
* **S3-5 | Partial-import rule & CTA:** Specify whether valid rows can proceed when error rows exist (recommended: allow partial import). Button label reflects the live action count (e.g., `Import 1,240 valid rows (skip 18 errors)`), updating immediately if duplicate policy changes.
* **S3-6 | Back / Import:** `Back` returns to Screen 2 with mappings intact (any mapping edit invalidates cached validation and requires re-validation). Clicking `Import ...` triggers write job with idempotency key and moves to Processing / Screen 4.

**State matrix**

| State | Behavior shown | Recovery path |
| --- | --- | --- |
| **Validating (loading)** | Inline progress indicator across table area; show row progress if server streams it. `Import` disabled. | `Cancel validation` returns to Screen 2 with mappings intact. |
| **Zero results on a tab** | Selecting `Errors` when 0 errors exist shows positive empty state (`No blocking errors — all 1,258 rows are ready to import`). | Switch to `All` or proceed with import. |
| **All rows invalid (0 valid)** | Disable primary import CTA; show clear summary explaining the top failure cause (e.g., `Email column appears to contain phone numbers`). | `Back to mapping`, `Download error rows`, or `Upload corrected CSV`. |
| **Multi-error row** | Never hide behind the first error. Show all reasons for that row inline or via an expandable row detail (e.g., `Invalid email; Missing account name; Unknown country code "UKK"`). | Fix in source CSV or adjust mapping. |
| **Validation timeout / 500** | Keep mappings intact; show retry banner without dumping user back to Screen 1. | `Retry validation` or `Back to mapping`. |

**Data bounds & truncation**
* **S3-7 | Preview cap vs pagination:** Clarify whether the table paginates the full file (e.g., 50 rows/page) or previews a capped subset (e.g., first 100 rows per tab) `[confirm with backend]`. If capped, display `Showing first 100 of 1,258 rows` explicitly.
* **S3-8 | Sort order & column overflow:** Default order inside each tab is ascending original CSV line number. Pin the `Row #` and `Status` columns during horizontal scroll so context is never lost; truncate long cell values with full text available on inspect.

**Narrow-screen stacking**
* Summary counts and filter tabs stay at the top (tabs wrap or scroll horizontally). Rows switch to stacked cards showing `Row #`, status badge, error/warning reasons first, then mapped key fields (`Account name`, `Email`). Primary import CTA pins above `Back`.

---

### Screen 4: Import complete summary (`S4-*`)

**Triggers & transitions**
* **S4-1 | Sync vs async processing handoff:** If committing exceeds the inline wait window `[confirm threshold with backend]`, display a pending state (`Importing 1,240 customers… 62% complete`) with polling status and a safe-exit note (`You can close this window — the import continues in the background and we will notify you when done`). Do not cancel the server job on modal close.
* **S4-2 | Parent list refresh:** When Screen 4 finishes (or when closing after completion), invalidate and re-fetch the underlying Customers list so newly imported records appear immediately without manual page reload.
* **S4-3 | Primary & secondary actions:**
  * `View imported customers`: Closes modal and applies an import-batch filter if supported `[confirm batch filter query param with backend]`; otherwise returns to the refreshed list.
  * `Download failed rows (.csv)`: Only shown when `skipped > 0` or `failed > 0`. Exports original row data, original row number, and failure reason.
  * `Import another CSV`: Resets all modal state (file, mapping, validation cache, counts) and returns to Screen 1.
  * `Done` / `X` / `Esc`: Closes immediately (no discard warning).

**State matrix**

| Outcome state | What must be shown | Recovery / next step |
| --- | --- | --- |
| **Full success** | Count `Created` (and `Updated` if update policy enabled), timestamp, and importing user. Hide error-download control. | `View imported customers` or `Done`. |
| **Partial success** | Separate counts for `Created`, `Updated`, `Skipped (validation)`, and `Failed (during import)`—never lump commit-time failures (e.g., race-condition duplicate, DB constraint) into validation skips. | `Download failed rows (.csv)` + `View imported customers`. |
| **Zero delta (all skipped)** | Neutral summary (`0 new customers created — all 142 rows matched existing records and were skipped`). Do not style or word this as a crash or celebratory import. | `Back to mapping` (if wrong key) or `Import another CSV`. |
| **Total failure (0 imported)** | Plain summary stating whether partial writes occurred or the batch rolled back cleanly `[confirm transaction atomicity with backend]`. | `Download failed rows`, `Retry failed rows` (if retryable), or `Start over`. |
| **Report download failed / expired** | Inline error beside download button (`Report expired after 24 hours` or `Download failed — try again`) without resetting the summary counts. | `Retry download` or note retention period. |

**Data bounds & truncation**
* **S4-4 | Large numbers & breakdown clarity:** Format counts with locale thousands separators (`1,240`, not `1240`). If an error preview list appears on Screen 4, cap it inline (e.g., first 5 failure reasons grouped by error type with row counts) and point to the CSV download for full detail.
* **S4-5 | Error report retention:** State how long `Download failed rows` links remain valid `[confirm retention window with backend]`.

**Narrow-screen stacking**
* Headline outcome and timestamp stack above the metric breakdown list (one metric per row or two-up summary grid). Primary CTA (`View imported customers` or `Done`) sits above `Download failed rows` and `Import another CSV`.

---

### Open backend confirmations before sprint start

Lock these six items in the API contract so the two frontend engineers don't guess independently:
1. Max file size, max row count, accepted delimiters, and headerless-CSV support (`S1-5`, `S2-2`).
2. Required unique customer key, alias auto-match dictionary, and whether custom fields are in scope (`S2-1`, `S2-5`).
3. Date/phone/multi-value parsing rules (`S2-5`).
4. Duplicate handling policies—existing customers and intra-file duplicates (`S3-3`).
5. Preview pagination vs row cap, plus sync-to-async job threshold and notification channel (`S3-7`, `S4-1`).
6. Commit atomicity (all-or-nothing vs per-row), idempotency key, import-batch filter support, and error-CSV retention window (`G-5`, `S4-3`, `S4-4`, `S4-5`).
