Pin a `[0.x]` shared-rules card above the four frames, then place `[1.x]–[4.x]` callout cards immediately beside each matching wireframe. Keep visual styling out of the cards—describe **triggers, state transitions, data rules, edge cases, accessibility behavior, and API boundaries**. Tag any undecided threshold or scope choice as `[TBD]` so engineers flag it instead of guessing a default.

---

### 0. Shared Modal Shell & Flow Rules (applies to all 4 screens)

- **`[0.1]` Entry, background & refresh:** Define how the modal opens (route param vs local state). Lock page scroll behind the modal and mark background content `inert`. On **cancel/discard**, do not refetch the underlying customer list; on **Screen 4 close/done**, invalidate/refetch it once.
- **`[0.2]` Header/footer pinning:** Step header and action footer stay fixed; only the body scrolls. Keep primary/secondary footer slots stable so button positions don't jump between steps.
- **`[0.3]` Dismiss, Escape & backdrop rules:**
  - *Screen 1 (no file staged):* `X`, `Cancel`, `Esc`, and backdrop click close immediately.
  - *Screen 1 (uploading/file staged), Screen 2, Screen 3:* Backdrop click does **nothing**. `X`, `Cancel`, and `Esc` open a discard confirmation (`Keep editing` / `Discard import`). Note that if an inline cell editor or dropdown is open on Screens 2–3, `Esc` closes **that control first**, not the modal.
  - *In-flight commit (between Screen 3 submit and Screen 4):* Disable close/cancel with an explanatory status, **or** support "Continue in background" `[TBD with BE]`.
  - *Screen 4 (complete):* `X`, `Esc`, `Done`, and backdrop click close with no confirmation.
- **`[0.4]` Stepper & Back-navigation matrix:** Forward clicks on unvisited steps are disabled. Define what happens when going backward:
  - `2 → 1`: Keeping the same file preserves mappings; replacing the file resets Steps 2–3.
  - `3 → 2`: Preserves mappings; changing a mapping warns before clearing any inline edits/exclusions made on Step 3.
  - `4 → any`: Disallowed (import already committed; hide or lock Back/stepper links).
- **`[0.5]` Session/upload expiry:** If the user leaves the tab idle and a server upload/job token expires, show a recoverable prompt that returns them to Step 1 (or re-uploads) rather than a generic 404/500.
- **`[0.6]` Permissions & quota gates:** Specify *where* RBAC (create vs update customers) and plan/contact-limit checks run—ideally surface missing create permission before Step 1 opens, and surface update-permission or quota overages before Step 3 commit.
- **`[0.7]` Focus & live-region contract:** Move focus to the modal title on open, to each new step heading on step change, and back to the triggering button on close. Announce upload/validation/import progress and row counts via `aria-live="polite"`, blocking errors via `aria-live="assertive"`.
- **`[0.8]` Shared copy & formatting rules:** Lock singular/plural templates (`1 row` vs `N rows`), locale-aware counts (`1,240`), one empty-cell placeholder (e.g., `—`), and consistent verb naming across buttons (`Next` / `Continue`, `Import N customers`).
- **`[0.9]` Analytics events (no PII):** List events and non-PII properties to emit—modal opened, file rejected (`reason`), auto-map count vs manual overrides, validation error codes, commit started/succeeded/failed, error CSV downloaded. Never log raw cell values.

---

### 1. Screen 1 — File Dropzone

- **`[1.1]` Accepted file rules:** Allow single-file selection via picker or drag-and-drop. Validate extension **and** MIME type (account for OS quirks like `.csv` reporting `text/plain` or `application/vnd.ms-excel`). Explicitly state whether `.tsv`, `.txt`, and `.xlsx` are rejected `[TBD]`.
- **`[1.2]` Rejection order & failure states:** Document the exact check order and copy for each error:
  1. Multiple files dropped (reject all; never silently pick the first or merge).
  2. Unsupported file type.
  3. Exceeds max file size `[TBD]`.
  4. Unreadable/corrupt file or unsupported encoding (state UTF-8 + BOM `\uFEFF` stripping, CRLF/LF handling, and whether semicolon/tab delimiters are auto-detected or rejected `[TBD]`).
  5. Empty file (0 bytes) or header-only file (0 data rows).
  6. Exceeds max row count `[TBD]`.
- **`[1.3]` Drag interaction guardrails:** Prevent default drop behavior across the modal/window so missing the dropzone never makes the browser navigate to or download the CSV. Do **not** show an "invalid file" state during `dragover` unless the browser exposes reliable file info—validate definitively on `drop`.
- **`[1.4]` Dropzone state machine:** `Idle` → `Uploading/Parsing` (cancel aborts the in-flight request cleanly and returns to `Idle`) → `Staged` (shows filename, human-readable file size, detected row count if available, plus `Replace`/`Remove`) OR `Error` (inline message; picking/dropping a new file clears it). Lock whether dropping a valid file **waits for `Next`** or auto-advances (default to waiting so users can confirm/replace).
- **`[1.5]` Sample template link:** Specify static file/route, exact column headers included, and that clicking it never closes the modal or clears staged state.
- **`[1.6]` Header-row assumption:** State whether row 1 is always treated as headers or whether a `"First row contains column headers"` toggle exists. If toggleable, document how toggling resets or updates Step 2 labels.
- **`[1.7]` Downstream consent/privacy note:** Clarify if a compliance/consent line belongs here (and keep duplicate-handling controls in one place—Step 2 or 3, not duplicated here).
- **`[1.8]` CTA gating:** `Back` hidden. `Next` disabled until exactly one valid, fully parsed file with `≥ 1` data row is staged.

---

### 2. Screen 2 — Column Mapping

- **`[2.1]` Row model & column identity:** One row per source CSV column, in original file order, keyed internally by **column index** (never header string, so duplicate CSV headers like two `Email` columns don't collide). Label blank headers explicitly (e.g., `Column D (untitled)`). Truncate long headers/samples with full-value reveal via tooltip or focusable control.
- **`[2.2]` Sample preview selection:** Show the first 2–3 **non-empty** values per column (not blindly rows 1–3, which may be blank) and handle columns that are 100% empty (`No sample values`).
- **`[2.3]` Auto-mapping rules:** Define deterministic matching: trim whitespace/BOM, case-insensitive exact match, plus an alias dictionary (e.g., `e-mail`, `email address` → `Email`) `[TBD: FE vs BE owns alias map]`. Specify auto-matched indicator behavior: clear/switch to manual as soon as the user overrides a dropdown.
- **`[2.4]` Unmatched columns & default:** Unmatched columns default to `Do not import` (ignored). Show a summary count of ignored columns so users know extra columns won't silently vanish or block progress.
- **`[2.5]` Required fields & conditional rules:** Pin a live required-field checklist (e.g., `Email` required—or conditional `Email OR External ID` `[TBD with BE]`). List whether `Next` requires every required field mapped.
- **`[2.6]` Duplicate destination mapping rule:** Pick **one** behavior when a destination field (e.g., `Email`) is already assigned to another column:
  - *Option A:* Disable the already-mapped option with `"Already mapped to [Source Col]"`.
  - *Option B:* Allow re-selecting and automatically unmap the previous column (with inline notice).
  - Clarify whether any field allows many-to-one mapping (e.g., multiple tag columns).
- **`[2.7]` Custom field creation scope:** State explicitly whether the dropdown is **existing fields only** or includes `+ Create custom field` inline `[TBD — high scope impact]`.
- **`[2.8]` Field-parsing & update semantics:** Document any type-level assumptions engineers would otherwise guess:
  - Combined `Full name` splitting (supported or out of scope?).
  - Multi-value delimiter inside cells (e.g., `Tags`: comma vs semicolon).
  - Date format / phone country default / boolean literals (`true`, `yes`, `1`).
  - **Empty cell on update:** When updating an existing customer, does a blank CSV cell *preserve* the existing value or *overwrite/clear* it?
- **`[2.9]` Dropdown ergonomics & scale:** Group options (`Required`, `Standard`, `Custom`), support type-to-filter/search if field count is high, ensure full keyboard navigation, and define overflow handling for wide CSVs (e.g., 50+ columns). Mark any `"Hide ignored columns"` filter as in-scope or out-of-scope `[TBD]`.
- **`[2.10]` CTA gating & transition failure:** `Back` enabled. `Next` (`Validate rows`) disabled until all required fields are mapped and no invalid duplicate mappings exist. While validation runs, show an in-flight state; if validation fails (network/5xx), stay on Step 2 with all mappings intact and show a retryable error.

---

### 3. Screen 3 — Row Validation Preview

- **`[3.1]` Preview data scope & performance model:** State whether the table holds **all rows** (paginated/virtualized) or a **server-sampled subset** (e.g., first N valid rows + all errors). Never let engineers render unbounded rows in the DOM or display a page-local error count as if it were the file total.
- **`[3.2]` Row numbering:** Display **CSV/spreadsheet line numbers** (header = row 1, first customer = row 2), not 0-based array indices, so users can cross-reference their source file. Keep the row-number column sticky during horizontal scroll.
- **`[3.3]` Bucket math & reconciliation:** Define mutually exclusive totals so counters always sum cleanly:
  `Total data rows = Ready to create + Ready to update + Skipped (duplicate policy / manual) + Errors`.
  State explicitly whether **warnings** are a *non-exclusive subset* of Ready rows and whether completely blank trailing CSV rows are stripped before counting.
- **`[3.4]` Severity taxonomy:**
  - *Error (blocks that row):* Invalid email, missing required value, invalid enum/date, field length limit.
  - *Warning (non-blocking):* Coerced/defaulted optional value, unrecognized tag `[confirm rules with BE]`.
  - *Multi-error cell/row:* How 2+ errors on the same row are surfaced (per-cell marker + row summary/tooltip).
- **`[3.5]` Duplicate handling (two distinct cases):**
  - *Within-file duplicates* (two rows share the same email/key): Lock rule—keep first, keep last, skip both, or flag as error `[TBD]`.
  - *Existing-record duplicates* (matches DB): Define the policy selector (`Skip existing` / `Update existing` / `Error`), default selection, and confirm that changing it immediately recomputes counts and row statuses (plus checks update permission).
- **`[3.6]` Filter tabs & empty states:** Define tab list (`All`, `Errors`, `Warnings`, `Ready`, `Excluded`), default active tab on entry (e.g., `All` vs `Errors` when error count > 0 `[TBD]`), and empty-state copy for each tab (e.g., `"No errors — every row is ready to import"`).
- **`[3.7]` Remediation model (lock scope!):**
  - *Read-only vs inline edit:* If editable, specify trigger (click/`Enter`), commit (`Enter`/blur), cancel (`Esc` reverts cell without closing modal), re-validation cadence (immediate client vs debounced server endpoint), **cascading duplicate re-checks** after editing a key field, undo/reset-to-original, and behavior if the user clicks `Import` with an active invalid edit.
  - *Manual row skip/exclude:* Checkbox or skip control per row. Clarify whether "Select all" applies to the **filtered view** or **all rows**, and confirm excluded rows update the import count immediately.
  - *Fix-offline export:* If `"Download error rows CSV"` exists, specify that it contains only currently failing rows (not manually excluded valid rows) plus an appended `error_reason` column.
- **`[3.8]` Partial vs all-or-nothing commit:** Explicitly state whether importing valid rows while errors remain is allowed (and show exact copy, e.g., `"Import 1,180 ready rows (60 will be skipped)"`) or whether errors must hit `0` first `[TBD]`.
- **`[3.9]` CTA gating & double-submit guard:** Disable `Import` when `readyCount === 0` (explain why). On click, attach an **idempotency key**, disable the button, and show `"Importing…"` so double-clicks cannot duplicate customers.
- **`[3.10]` Commit error & race handling:** Distinguish two failure classes:
  - *Definite failure (4xx/quota/validation rejected):* Stay on Step 3, preserve edits/exclusions, show retryable banner.
  - *Ambiguous failure (timeout/dropped connection after send):* Poll job status or prompt status check—do **not** blindly offer a duplicate-creating retry.
  - Note that concurrent DB writes between preview and commit can still produce post-commit skips/failures on Step 4.

---

### 4. Screen 4 — Import Complete Summary

- **`[4.1]` Three outcome variants:** Wireframe/annotate all three—do not build only the happy path:
  1. *Full success:* All attempted rows created/updated, `0` unexpected failures.
  2. *Partial success:* Mix of created/updated, skipped, and/or commit-time failures.
  3. *Total failure / background handoff:* `0` imported due to system error (with retry/support path), **or** large import still running asynchronously (`"Running in background"` state with status/notification behavior `[TBD]`).
- **`[4.2]` Outcome metrics & zero-count rule:** Show filename, completion timestamp, and reconciled counts: `Created`, `Updated`, `Skipped` (break down duplicate-policy vs manually excluded vs preview-error if shown), and `Failed during import` (distinct from preview skips). Lock whether zero-count lines stay visible as `0` or collapse when zero.
- **`[4.3]` Downloadable report contract:** Specify exact downloadable file(s)—typically **failed/skipped rows only** (original columns + original CSV row number + `status` + `error_reason`), filename pattern, and link expiry/retention state (if time-limited). Note explicitly if a full audit CSV is out of scope.
- **`[4.4]` Post-import CTAs & navigation:**
  - *Primary (`View imported customers`):* Clarify whether it navigates to the customer list **filtered to this batch** (requires backend `importId` filter!) or just closes onto the refreshed list `[TBD]`.
  - *Secondary (`Import another file`):* Resets **all** wizard state, staged file, mappings, edits, and error banners back to Step 1 cleanly.
  - *Dismiss (`Done` / `X` / `Esc`):* Closes modal and refreshes underlying list. Avoid firing a redundant success toast if Screen 4 already served as confirmation.
- **`[4.5]` Out-of-scope / side-effect callouts:** Explicitly state:
  - Whether **`Undo / rollback import`** is out of scope for v1.
  - Whether an **Import History** page exists for later report re-downloads.
  - Whether imported customers trigger downstream automations/emails/webhooks (if no, state `"No emails sent on import"` so engineers don't wonder if a toggle is missing).
- **`[4.6]` Back & reload safety:** No `Back` button. Refreshing the browser on Screen 4 must never re-submit the import.

---

### Two-Engineer Split & Day-0 Locks

Split naturally at the validation boundary:
- **Engineer A:** Modal shell (`[0.x]`) + Screen 1 (dropzone/parse) + Screen 2 (mapping).
- **Engineer B:** Screen 3 (validation preview/table/remediation) + Screen 4 (commit/summary/downloads).

**Freeze these 4 shared contracts before splitting:**
1. **Wizard state schema & reset/back-invalidation rules** (single store/reducer owned jointly).
2. **Destination field schema + error-code enum** (drives mapping dropdowns, badges, and microcopy consistently).
3. **Parse / validate / commit API contract** (client- vs server-side parsing, pagination/sampling shape, sync vs async job polling, idempotency key, `importId`).
4. **Shared UI primitives** (fixed header/footer chrome, discard-confirm dialog, inline error banner, download helper).

**Quick `[TBD]` decisions to confirm with PM/BE before kickoff:**
- Max file size, max row count, supported file extensions/delimiters
- Sync vs async commit threshold & `"Continue in background"` support
- Required-field rule & custom-field inline creation (yes/no)
- Blank-cell update behavior (preserve vs overwrite) & within-file duplicate winner
- Read-only vs inline editing on Step 3 & partial import allowed (yes/no)
- `View imported customers` batch filtering & `Undo import` (in/out of scope for v1)
