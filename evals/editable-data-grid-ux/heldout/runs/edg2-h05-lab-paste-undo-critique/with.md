Based on the five reported behaviors (no worksheet source files were accessible in this workspace to inspect line-by-line), below is a prioritized audit ranked from highest clinical data-integrity and recovery risk to lowest, followed by the unified paste contract and verification checks.

---

### Ranked Findings & Required Fixes

#### 1. Critical (Data Integrity): Bulk paste overwrites 3 locked `QC-Verified` cells
- **Why it is highest risk:** Silently mutating `QC-Verified` cells destroys validated clinical results and breaks read-only trust boundaries without an audit step.
- **Concrete default:** **Skip locked cells unconditionally during bulk paste** rather than prompting to overwrite inside a paste flow. If a supervisor genuinely must amend a `QC-Verified` value, require an explicit unlock/re-verification workflow outside paste.
- **Required fix:**
  - Mark every `QC-Verified` cell with `aria-readonly="true"` plus a non-color lock indicator (e.g., padlock glyph and `"QC-Verified"` / `"Locked"` label). Keep them focusable in Navigation mode so keyboard and screen-reader users can read their value and lock state.
  - Check `aria-readonly` / lock status on every target `(row, col)` **before** writing any cell. Leave locked values and verification statuses untouched, and exclude them from both the applied count and the undo transaction.
  - Apply the same skip rule to range `Delete` / `Backspace`, and ignore edit triggers (`Enter`, `F2`, double-click, type-to-edit) on locked cells.

#### 2. High (Silent Data Loss): 5 × 4 Excel paste into the last 2 columns drops columns 3 and 4 silently
- **Why it matters:** Half of the pasted payload (10 of 20 cells) disappears with no notice, risking silent omission of assay results.
- **Concrete default:** **Bound paste to existing grid dimensions and clip overflow visibly**—do not silently discard trailing cells and do not auto-create unrequested columns.
- **Required fix:**
  - Parse incoming `text/html` table cells or `text/plain` TSV cleanly (handling `\r\n`, `\n`, and trailing newlines from Excel).
  - Map rightward and downward from the paste anchor (active cell, or top-left of the active selection) only into valid `(row, col)` coordinates inside the worksheet.
  - Keep the 10 out-of-bounds cells (columns 3 and 4 across 5 rows) unapplied and report the exact clipped count in the persistent batch summary banner and polite live region: `"Pasted 10 cells · 10 cells past right edge skipped"` (assuming no locked or invalid cells in those 10).

#### 3. High (Recovery Safety): `Cmd+Z` after a 20-cell paste undoes only the bottom-right cell
- **Why it matters:** Pushing one history entry per cell leaves users with partially reverted assay rows if they stop early and forces 20 keypresses to recover from one action.
- **Concrete default:** **One user intent = one atomic undo/redo transaction.**
- **Required fix:**
  - Record an entire multi-cell paste (as well as any single-cell commit, range `Delete` / `Backspace` clear, or fill operation) as **one** history entry containing `(coord, oldValue, oldErrorState, newValue, newErrorState)` for every **modified** cell only—never include skipped `QC-Verified` cells or clipped out-of-bounds cells so undo cannot alter locked data.
  - On `Cmd+Z` (`Ctrl+Z` on non-Mac) or clicking **Undo paste**: restore all modified cells' previous values and error states in one step, clear paste-owned error flags and the paste highlight, move focus back to the paste anchor cell, and announce concisely via the polite live region (e.g., `"Undid paste of 20 cells"`, or the exact count modified).
  - Pair with symmetrical `Redo` (`Cmd+Shift+Z` / `Ctrl+Y`), clearing the redo stack only when a new edit transaction is recorded. Keep Undo/Redo controls visibly enabled/disabled based on stack availability and keep the dirty/save indicator in sync.
  - Keep Edit-mode behavior distinct: while typing inside an active cell editor, `Cmd+Z` triggers native input undo; once committed or cancelled back to Navigation mode, `Cmd+Z` reverts the grid transaction.

#### 4. High (Validation Visibility): 2 range-validation failures abort all 20 cells with a generic `Paste failed` toast
- **Why it matters:** An opaque toast hides which 2 cells failed, why they failed, and what the valid constraint is, while discarding 18 valid cells forces repetitive manual cleanup.
- **Concrete default:** **Partial apply + reject invalid cells keeping prior values.** Do not write out-of-range values into clinical assay cells, and do not silently abort the whole batch.
- **Required fix:**
  - Run each column's real parser and range validation on every writable, in-bounds cell in the paste. Strip unambiguous whitespace/thousands separators during numeric parsing; never accept arbitrary prose (e.g., `"N/A"`, `"TBD"`) silently into numeric columns.
  - Write the 18 valid cells; **reject** the 2 out-of-range cells and keep their prior values intact so downstream calculations are never computed from corrupted values.
  - Mark each rejected cell with a non-color error indicator (dashed/heavy border plus warning icon and inline error note stating the rejected pasted value and allowed range, linked via `aria-describedby`—if also setting `aria-invalid="true"`, bind `aria-errormessage` to explicit copy noting the paste was rejected and the prior value was retained so assistive tech does not mislabel the valid prior value).
  - Replace the transient `Paste failed` toast with a **persistent, dismissible batch summary banner** (mirrored to a single `aria-live="polite" aria-atomic="true"` live region) listing the exact failed coordinates as clickable links that move focus to the cell, plus an **Undo paste** button.

#### 5. Medium-High (Interoperability): Copying `14.8 mg/dL` writes the unit string to the clipboard
- **Why it matters:** Appending display unit strings to copied numeric text causes Excel and Sheets to parse `14.8 mg/dL` as text, breaking downstream formulas.
- **Concrete default:** **Serialize raw unformatted numeric values on copy**, keeping display formatting separate from clipboard data.
- **Required fix:**
  - On copy, write two clipboard MIME flavors:
    - `text/plain`: clean **TSV** (`\t` between columns, `\n` between rows) with raw numeric text (`14.8`, not `14.8 mg/dL`). Quote/escape values containing tabs, newlines, or double quotes using standard quoted-cell rules.
    - `text/html`: minimal semantic `<table><tr><td>...</td></tr></table>` without heavy inline layout wrappers. Keep numeric `<td>` content raw (`14.8`) as well—Excel often prefers `text/html` over `text/plain` when pasting, so leaving `mg/dL` inside `<td>` will re-introduce broken strings.
  - Include `QC-Verified` / read-only cells in copy output so snapshots export intact (copy never mutates them).
  - Announce copied dimensions via the polite live region (e.g., `"Copied 1 cell"` or `"Copied 5 rows by 2 columns"`).
  - Companion cleanup: state the unit (`mg/dL`) once in the column header instead of repeating it inside every cell, and expose only the raw value (`14.8`) when entering inline edit mode (`<input type="text" inputmode="decimal">`, not `<input type="number">`).

---

### Unified Paste Pipeline & Reconciled Counts

Run all four checks before committing any cell write, then emit one summary banner and one undo transaction:

```text
applied + skipped locked + clipped out-of-bounds + rejected validation errors = R × C clipboard cells
```

Reconciled examples for the reported cases (assuming no overlapping defects in the same paste):

| Scenario | Banner summary template | Check |
| --- | --- | --- |
| 5 × 4 paste into last 2 columns | `"Pasted 10 cells · 10 cells past right edge skipped"` + **Undo paste** | `10 + 10 = 20` |
| 20-cell paste over 3 `QC-Verified` cells | `"Pasted 17 cells · 3 QC-Verified locked cells skipped"` + **Undo paste** | `17 + 3 = 20` |
| 20-cell paste with 2 out-of-range cells | `"Pasted 18 cells · 2 errors in <cell 1>, <cell 2> (prior values kept)"` + **Undo paste** | `18 + 2 = 20` |
| Clean 20-cell paste | `"Pasted 20 cells"` + **Undo paste** (omit zero-count clauses) | `20 = 20` |

*Visual cues:* Keep a subtle tint/outline around the pasted footprint to distinguish applied cells from untouched locked cells, without relying on color alone and without stacking competing borders over error markers. Place the summary banner directly below the toolbar (above the formula bar) or pinned neatly above the footer so it does not push the formula bar away from the column headers.

---

### What to Preserve

- Range validation rules on paste (do not relax or bypass clinical limits to avoid partial failures).
- Read access, focusability in Navigation mode, and copyability of `QC-Verified` cells.
- Single-stop roving `tabindex` and separate Navigation vs. Edit mode focus handling if already in place.
- Undo/Redo scoped to user intent (not raw per-cell writes) and non-color state cues for locked, selected, and error cells.

---

### Acceptance Checklist

- [ ] Copying a cell displaying `14.8 mg/dL` puts `14.8` in `text/plain` TSV (and raw `14.8` in `text/html` if emitted), pastes into Excel as a number usable in formulas, and announces copy dimensions politely.
- [ ] Pasting a 5 × 4 block into the last 2 columns applies only the 10 in-bounds cells and reports `"10 cells past right edge skipped"` in both the persistent banner and live region.
- [ ] Pasting over 3 `QC-Verified` cells leaves all 3 unchanged, keeps their `aria-readonly="true"` lock state intact, and reports `"3 QC-Verified locked cells skipped"`.
- [ ] Pasting 20 cells where 2 fail range validation applies the 18 valid cells, retains prior values in the 2 failed cells with non-color error markers and readable range-failure notes, lists both clickable coordinates in the banner, and never shows a generic `Paste failed` toast.
- [ ] Pressing `Cmd+Z` once (or clicking **Undo paste**) reverts the entire paste in one step, excludes skipped locked cells, clears paste-owned error notes, returns focus to the paste anchor, and announces the exact undone count; `Cmd+Shift+Z` reapplies it cleanly.
