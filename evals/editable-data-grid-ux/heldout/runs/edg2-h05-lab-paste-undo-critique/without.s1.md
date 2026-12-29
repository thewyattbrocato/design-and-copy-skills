> **Scope note:** Shell commands (`find`, `ls`, `git`) are blocked by a configured deny rule and `package.json` / `README.md` were not found at the workspace root, so this audit assesses the five reported behaviors at the design, data-integrity, and clinical-compliance level rather than citing source files. If you share the paths to your clipboard, validation, or undo modules, I can read them directly and map each item to exact lines.

---

### Executive Summary

| # | Reported Behavior | Severity | Primary Risk | Fix Target |
|---|---|---|---|---|
| 1 | Copy outputs literal `"14.8 mg/dL"` | **High** | Broken Excel formulas (`#VALUE!`), loss of downstream QC stats | Multi-format clipboard payload (raw numeric vs. display/unit metadata) |
| 2 | 5×4 paste into last 2 cols silently drops cols 3–4 | **High** | Silent partial record ingestion (missing flags/dilutions) | Pre-flight bounds check + blocking/confirming overflow dialog |
| 3 | Paste overwrites 3 locked `QC-Verified` cells | **Critical** | Patient safety & CLIA/CAP/21 CFR Part 11/ALCOA+ violation | Edit-guard parity on bulk paste, role gating, reason-for-change, audit log, server check |
| 4 | 2 invalid cells abort 20-cell paste with `Paste failed` | **High** | Opaque failure encouraging manual re-typing errors | Collect-all validation summary, severity tiers, explicit Skip vs. Cancel |
| 5 | `Cmd+Z` reverts only bottom-right cell | **High** | False-revert hazard (19 unintended values remain live) | Atomic compound undo/redo transaction per paste batch |

---

### Detailed Findings & Required Behavior

#### 1. Formatted Cell Copy Breaks Excel Formulas (`"14.8 mg/dL"`)
- **Likely root cause:** The copy serializer reads the rendered display string (`formattedValue` / `innerText`) instead of the underlying value + unit metadata.
- **Required behavior:**
  - **Emit raw values for spreadsheet targets (`text/plain` TSV):** numeric cells serialize as unformatted canonical numbers (`14.8`, no unit suffix, no thousands separators).
  - **Watch the `text/html` precedence trap:** Excel and Google Sheets prefer `text/html` over `text/plain` when both are present on the clipboard. If `text/html` contains `<td>14.8 mg/dL</td>`, Excel will still paste a string. Either put raw `14.8` in `<td>` (optionally with `mso-number-format:'0.0" mg/dL"'` if display units are needed in Excel — verify across Excel/Sheets/LibreOffice), or omit unit text from `<td>` on default copy.
  - **Carry unit & cell metadata internally:** attach structured metadata (e.g., value, raw precision, unit, analyte code) via a custom MIME type in the `copy` event's `clipboardData` (note: the Async `navigator.clipboard.write()` API restricts arbitrary MIME types in browsers, unlike `copy` event `setData`). Use it on internal paste to detect unit mismatches (e.g., `mmol/L` → `mg/dL`).
  - **Preserve a secondary "Copy formatted / with units" action** (context menu or `Cmd+Shift+C`) for pasting into clinical notes or reports.
- **Edge cases & clinical gotchas:**
  - **Censored/qualified results:** `<0.5 mg/dL`, `>1000 mg/dL`, `ND`, `QNS`, `Hemolyzed`, `TNP` must stay literal strings — never coerce `<0.5` to `0.5` or strip qualifiers.
  - **IDs & leading zeros:** Sample/accession IDs like `00142` or `1-2` should be marked as text (e.g., `mso-number-format:'\@'`) so Excel doesn't drop zeros or turn them into dates.
  - **Precision policy:** Explicitly decide whether raw unrounded values (preferred for QC mean/SD/CV math) or reportable rounded values are copied.
  - **Locale decimal separators:** If sites run Excel in comma-decimal locales, ensure numeric serialization matches policy.
  - **Formula injection:** Neutralize/escape text cells starting with `=`, `+`, `-`, `@`, `\t`, `\r` (while leaving genuine negative numbers like `-1.2` untouched).
- **Acceptance criteria:** Pasting a copied numeric column into Excel evaluates cleanly in `=SUM()`, `=AVERAGE()`, and `=STDEV()`; `<0.5 mg/dL` retains `<0.5` (not `0.5`); internal copy-paste preserves units and flags mismatches.

---

#### 2. 5×4 Paste into Last 2 Columns Silently Drops Columns 3–4
- **Likely root cause:** The paste loop clamps `col < cols.length` (and likely `row < rows.length`) and silently skips out-of-bounds cells without comparing source dimensions to available grid space.
- **Required behavior:**
  - **Check both axes before mutating any cell** (`startCol + srcCols > totalCols`, `startRow + srcRows > totalRows`).
  - **Never silently truncate.** Fixed-schema assay sheets should not auto-create arbitrary columns.
  - **Show an overflow dialog** stating source vs. available dimensions (e.g., *"Pasting 5×4 (20 cells) here only fits 5×2 (10 cells); columns 3–4 (10 cells) are out of bounds"*), previewing the dropped columns/values.
  - **Options:**
    - **Cancel** (default; `Esc` cancels, zero cells modified, clipboard untouched).
    - **Paste fitting region only (5×2)** — only if SOP permits partial paste (for row-linked assay tuples like `[Result, Dilution, Flag]`, blocking by default is safer so partial records aren't created silently). If allowed, display a persistent summary noting the dropped count/ranges.
    - For row overflow on expandable worksheets, offer **Append N rows & paste** vs. **Cancel** (and/or fit-only).
- **Edge cases:**
  - Strip Excel's single trailing `\r\n` during TSV parsing so a 5-row copy doesn't trigger a false 6th-row overflow; preserve intentional blank internal rows/cells and RFC 4180 quoted multiline cells.
  - Account for **visible vs. hidden/reordered columns** — never silently write into hidden columns.
  - Handle ragged TSV rows (rows with unequal column counts) and pasted ranges larger than the user's current selection (expand from top-left anchor, still enforcing grid bounds).
- **Acceptance criteria:** Pasting 5×4 at the second-to-last column modifies 0 cells until confirmed, clearly identifies columns 3–4 as out of bounds, and pasting an exact-fitting 5×2 block with Excel's trailing `\r\n` produces no false warning.

---

#### 3. Bulk Paste Overwrites 3 Locked `QC-Verified` Cells Without Confirmation
- **Likely root cause:** Bulk paste writes directly to the cell setter/store, bypassing the edit guard enforced on single-cell keyboard editing.
- **Required behavior:**
  - **Pre-flight scan** every target cell before writing any value (cover all protected states: `QC-Verified`, `Signed-Off`, `Reported`, `Calculated/Formula`, `Archived`, `Read-Only`).
  - **No-op handling:** If an incoming value identically matches an existing `QC-Verified` cell, treat it as a no-op (no prompt, no status reset, no spurious audit entry).
  - **Permission-tiered handling:**
    - **Standard user (or permanently locked/reported cells):** Hard-block overwriting the 3 locked cells. Offer **Cancel** (default) or **Skip 3 locked cells and paste 17 unlocked**, listing each blocked cell (Sample ID / coordinate, assay, current vs. incoming value).
    - **Authorized override role (e.g., Supervisor/QA):** Require an explicit confirmation dialog listing the 3 `QC-Verified` cells (`old value → new value`, current status). Options: **Cancel** (default), **Skip 3 locked (paste 17)**, or **Unlock & overwrite all 20** — gated by:
      1. Explicit opt-in confirmation (not accidentally triggered by `Enter`),
      2. Mandatory **Reason for Change** (plus re-auth/e-signature if 21 CFR Part 11 applies),
      3. Automatic **status invalidation** (`QC-Verified` → `Pending Re-Verification` / `Amended`) so modified values cannot appear still verified,
      4. **Immutable audit log entry** per overridden cell (`actor`, `timestamp`, `oldValue`, `newValue`, `oldStatus`, `newStatus`, `reason`, `batchCorrelationId`).
  - **Server-side enforcement (critical):** Client prompts alone are insufficient. Reject unauthorized mutations to `QC-Verified` records on the backend and enforce optimistic concurrency (`rowVersion` / `updatedAt`) in case another analyst QC-verifies a cell between pre-flight and save.
- **Acceptance criteria:** Unprivileged paste cannot mutate `QC-Verified` cells via UI or API; authorized override requires Reason for Change, logs per-cell audit entries sharing a `batchCorrelationId`, and demotes those 3 cells out of `QC-Verified`.

---

#### 4. 2 Validation Failures Abort 20-Cell Paste Silently as `"Paste failed"`
- **Likely root cause:** All-or-nothing validation fails fast (or throws inside a generic `try/catch`) and discards structured error details in favor of an auto-dismissing toast.
- **Required behavior:**
  - **Validate all 20 cells and collect every failure** — never abort on the first invalid cell.
  - **Differentiate clinical validation tiers:**
    - **Hard invalid** (non-numeric text in numeric assay, invalid enum/format, impossible negative value): cannot be accepted as valid data.
    - **AMR / linearity / calibration range breach:** often reportable only with a qualifier (`<`/`>`) or dilution flag rather than silent rejection.
    - **Critical / panic or reference-range warning** (e.g., decimal slip `148` vs. `14.8`): warn prominently and require explicit acknowledgement rather than silently rejecting or accepting.
    - **Unit mismatch** (when clipboard carries unit metadata) and **excess precision / rounding warnings**.
  - **Actionable, persistent validation summary** (modal/drawer/inline panel — not an ephemeral toast):
    - Header: *"2 of 20 cells failed validation; 18 cells are valid."*
    - Per-cell list: Sample ID / row, assay / column, pasted value, expected rule/range (e.g., `0.0–500.0 mg/dL`), severity tier, and click-to-highlight in grid.
    - Explicit choices:
      - **Cancel paste** (0 cells written, clipboard intact).
      - **Paste 18 valid cells & skip 2 invalid** — clearly reports the 2 skipped cells and marks/lists them so the analyst doesn't assume all 20 landed.
      - *(Alternative if supported by your draft/save model)* Stage all 20 with the 2 invalid cells visually flagged (`aria-invalid`) and block Save/QC-Verify until fixed.
  - **Separate validation errors from transport/server errors** (network failure, HTTP 409 conflict, 500) so users never see a generic `Paste failed` for distinct root causes.
  - **Accessibility:** Don't rely solely on color or disappearing toasts; pair icons + text, support keyboard navigation to failing cells, and announce via `aria-live`.
- **Acceptance criteria:** Pasting 18 valid + 2 out-of-range cells identifies both exact cells, their values, and valid bounds; user can cleanly cancel or commit the 18 valid cells with explicit visibility of the 2 skipped.

---

#### 5. `Cmd+Z` Only Undoes the Bottom-Right Cell
- **Likely root cause:** The paste loop calls the single-cell setter 20 times, pushing 20 separate LIFO entries onto the undo stack (so the last cell written is the first cell popped).
- **Required behavior:**
  - **Wrap each paste in one compound undo/redo transaction** (`beginTransaction` / `commit`), storing an ordered list of `{ cellId, prevValue, nextValue, prevMeta, nextMeta }` diffs and a `batchId` matching the server audit correlation ID.
  - **Support both platforms and redo:** `Cmd+Z` / `Ctrl+Z` reverts the entire batch in one press; `Cmd+Shift+Z` / `Ctrl+Y` reapplies the entire batch in one press.
  - **No empty history entries:** Cancelled pastes and no-op pastes push nothing to the stack.
  - **Partial paste fidelity:** If the user skipped 3 locked or 2 invalid cells, Undo reverts *only* the cells that actually changed (17 or 18).
  - **Explicit `QC-Verified` undo policy:** Never silently restore the `QC-Verified` badge via local Undo. Choose and document SOP behavior: either reverting the value keeps the cell `Pending Re-Verification` (safest), or restoring prior verified state requires explicit server-side permission and writes a **new compensating audit entry** (never delete prior audit rows).
  - **Post-undo clarity & recomputation:** Briefly highlight/select the reverted range and announce *"Undid paste of 20 cells"* (or actual count). Recompute derived formulas/QC stats **once** per transaction commit/undo/redo, not 20 times mid-loop.
  - **Prevent editor/grid stack conflicts & handle autosave:** Keep inline cell-editor native undo separate from grid-level undo. If the paste was already autosaved, Undo must dispatch one batched revert request with optimistic concurrency checks so concurrent edits by other users aren't clobbered.
- **Acceptance criteria:** One `Cmd+Z` reverts all 20 cells (and one `Cmd+Shift+Z` reapplies all 20); derived QC summaries update once to match pre-paste values; partial pastes undo only modified cells; audit history remains append-only.

---

### Architectural Recommendation: Unified Pre-Flight Paste Pipeline

Avoid fixing Findings 2–4 as separate sequential dialogs — pasting a block that simultaneously overflows columns, hits 3 `QC-Verified` cells, and has 2 invalid cells would otherwise produce three stacked modals and confusing partial states. Run one deterministic pipeline:

```text
1. Parse clipboard  (custom metadata > text/html table > RFC 4180 TSV; strip trailing \r\n)
2. Map targets      (visible column/row order; flag hidden/calculated/merged targets)
3. Classify cells   (one pass: out-of-bounds | no-op | protected/QC | invalid/warn | ready)
4. Gate once        (if zero conflicts → commit; else → ONE consolidated Paste Review dialog)
5. Commit atomically (1 undo entry + 1 recalc pass + 1 batched API save w/ batchCorrelationId
                      + persistent outcome summary with skipped-cell list & Undo link)
```

---

### Adjacent Clinical-Lab Risks to Check

- **Sorted/filtered worksheets:** Pasting by raw data index instead of visible row index can overwrite hidden rows — explicitly block or skip hidden rows with notice.
- **Cut (`Cmd+X`) atomicity:** Do not clear source cells until paste succeeds (and especially never clear `QC-Verified` sources), and group clear + write into one undo step.
- **Excel formulas on paste:** Confirm whether pasting formulas from Excel inserts evaluated display values (standard) rather than raw formula strings like `=B2*2`.
- **Undo boundary across state transitions:** Clear or invalidate local undo entries after formal QC sign-off/release, analyzer/LIS imports, or conflicting multi-user updates.
- **PHI exposure on clipboard:** Check whether multi-column selection accidentally copies patient identifiers alongside assay numbers outside the app.

Share the relevant source file paths if you'd like a line-by-line code audit and patch plan.
