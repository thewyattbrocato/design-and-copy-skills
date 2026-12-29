# Layout, visual states, and grid chrome

Load this reference when building, styling, or reviewing spreadsheet-style editable grids, cell borders, frozen panes, visual cell states, formula/detail bars, and bottom status bars.

## Density and cell borders

- Unlike read-only comparison tables (where hairlines or whitespace alone reduce clutter), editable spreadsheet grids need **light horizontal and vertical cell borders** (`1px` subtle neutral rule) so every cell reads as an independent click, focus, and paste target.
- Keep row height compact and consistent: roughly `32px–38px` as a starting point for dense desktop worksheets (`40px–44px` when touch input is common), with cell text `13px–14px` and horizontal cell padding `8px–12px`.
- Avoid heavy zebra striping, drop shadows inside cells, card containers around rows, or rounded pills inside ordinary numeric cells. Reserve color and border weight for real interaction states.
- Right-align numeric columns with `font-variant-numeric: tabular-nums`; left-align text and identifiers. Place the unit or currency **once**—either in the table caption/group header for uniform matrices (e.g., `Rates (USD)`) or in each column header when units vary by column—never duplicate it in both the caption and every column header, or inside every editable cell. Defer exact decimal precision and negative-number conventions to `data-tables`.
- Keep headers on one or two clean lines (`white-space: nowrap` for numeric columns and dates); avoid rotated headers.

## Frozen panes and overflow cues

- Always use `border-collapse: separate; border-spacing: 0;` with `box-sizing: border-box` and explicit pixel widths (e.g., `table-layout: fixed` or fixed `<col>` widths) on tables with sticky headers or sticky columns. `border-collapse: collapse` breaks sticky positioning and border rendering across browsers.
- Pin the column header row (`position: sticky; top: 0`) and the leading row-identifier column (`position: sticky; left: ...`), verifying that every sticky column's `left` offset equals the **exact cumulative width** of the sticky columns before it (e.g., if a row-number gutter is `38px` wide, the frozen identifier column starts at `left: 38px` on **both** `<th>` header and `<td>` body cells—never leave a gap or overlap the next column).
- **Watch the `position: relative` specificity trap:** Never combine a higher-specificity base cell rule like `table.grid tbody th, table.grid tbody td { position: relative; }` with a lower-specificity `.sticky-col { position: sticky; left: 38px; }` rule—CSS cascade silently flips `sticky` back to `relative` while keeping `left: 38px`, shifting every frozen body cell right across its neighboring column. `position: sticky` already acts as a containing block for `position: absolute` pseudo-elements/badges; apply `position: relative` only to `:not(.sticky-col)` (or give the sticky rule strictly higher specificity, or put `position: relative` on an inner wrapper `<div>`).
- Layer `z-index` cleanly: top-left corner cell (`z-index: 4`) > column headers (`3`) > sticky row-identifier cells (`2`) > scrolling body cells (`1`).
- Give every frozen cell a **fully opaque background** matching its surface (header tint or body white) so scrolled values never bleed through behind text.
- Separate frozen panes from scrollable columns with a slightly stronger edge border or subtle directional shadow (`box-shadow`) only on the scroll edge.
- Keep column headers collision-free: allocate enough column width for any short tag (`Calc`, small lock icon) or stack the badge neatly on a second subtle line inside `<th>` rather than letting inline text overflow into the adjacent header.
- When additional columns or rows lie outside the `1280x800` viewport, use **non-overlapping** overflow cues: a slightly peeked next column, a subtle right/bottom edge gradient fade, or visible scrollbars (and report exact remaining column counts accurately—never say "3 more" if the first listed column is already visible). **Never** float a `"More cols →"` pill on top of header labels or sub-headers, and never let shortcut hints clip off the right edge of a bar.
- If a summary `Totals` row sits at the bottom of a worksheet, pin or clearly rule it off (`border-top: 2px`) and style it as read-only, leaving comfortable breathing room so the last visible data row is never clipped behind it.

## Distinguishing cell states without color alone

Every state below must remain recognizable in grayscale:

| State | Required visual treatment |
| --- | --- |
| **Default editable** | Plain surface, light neutral gridline border, clean display text (no permanent `<input>` box). |
| **Navigation-mode active cell** | Crisp `2px` high-contrast focus ring (solid outline, offset inside cell edge so sticky headers never clip it), display text intact, coordinate echoed in formula bar. |
| **Cell edit mode** | Unmistakably distinct inline editor inside exact cell bounds: crisp white input surface, strong focus ring, raw unformatted value with a visible text caret (never formatted currency/unit suffixes or a subtle lookalike of the Navigation ring), and optional subtle `EDIT` cue while neighboring cells stay in display styling. |
| **Multi-cell range selection** | Soft surface tint across the contiguous rectangle plus a continuous outer bounding border (`1.5px–2px`)—distinct from the single active cell ring (keep active anchor cell crisp inside or framed). |
| **Read-only / calculated / locked** | Slightly muted surface tint (subtle cool gray), optional quieter text weight, and a **non-color lock indicator** (small padlock SVG glyph, header badge such as `"Calc"` / `"Locked"`, or dashed/diagonal subtle cue on hover/detail bar). Never rely on light gray text alone at low contrast (keep text >= 4.5:1). |
| **Recently pasted block** | Subtle distinct outline/tint (e.g., dashed accent border or quiet soft wash) distinguishing applied cells from skipped locked cells inside the same paste footprint. |
| **Inline validation error** | Heavy or dashed error border **plus** a non-color marker (warning triangle / exclamation icon, corner flag, or short inline tag) and readable error copy naming the cell coordinate and fix (inline note, popover near the cell, or anchored in the formula/banner strip). |

- Avoid stacking multiple competing thick dashed colored borders around the same cell (e.g., paste border + selection border + error border fighting on one edge). Keep a paste footprint quiet (soft wash or thin subtle accent outline), reserve solid crisp outlines for the active cell and range, and give validation errors clear marker precedence.
- When demonstrating a design mockup for review, make sure Navigation mode and Edit mode look unmistakably different from each other and from a selected range. Keep any review legend unobtrusive at the very bottom footer—never crowd the formula bar with mockup commentary chips.

## Formula/detail bar and status bar

Keep chrome restrained—this is a working dense tool, not a marketing dashboard. No hero banner, oversized KPI cards, or decorative chrome stealing vertical space above the grid.

- **Top toolbar (compact, single line, ~36–44px):** Sheet title/context, quiet primary action only if needed, and optional compact search/filter or Undo/Redo if not placed in the footer.
- **Formula/detail bar (directly above the column headers, ~30–36px):**
  - Left box: active cell coordinate chip (`B4` or `D5:E7`, monospaced or tabular).
  - Center/right strip: authentic active cell raw value, evaluated formula (showing both expression and result when derived), validation error explanation, or lock note (`"Read-only: calculated from Qty x Unit Cost"`). Keep it free of preview badges or legend labels.
- **Batch-paste feedback banner (conditional, compact):** Appears immediately below the toolbar (above the formula bar) or pinned neatly above the footer after a paste or bulk clear, keeping the formula bar docked directly above the column headers like a real spreadsheet. States exact reconciled counts (pasted, skipped locked, clipped, error coordinates) and an inline **Undo paste** button plus dismiss control.
- **Bottom status bar (~28–34px):**
  - Left: quiet selection summary (`"6 cells selected · Sum 1,420 · Avg 236.67"` or range min/max when numeric).
  - Right: compact Undo/Redo buttons (showing disabled state when stack is empty) and a quiet save-status indicator (`"All changes saved"`, `"Saving…"`, or `"3 unsaved changes"`).

## Fitting cleanly inside `1280x800`

For static review builds at `1280x800`:
- Fill the viewport purposefully without awkward empty bands or clipped bottoms: budget vertical height using `height: 100vh; display: flex; flex-direction: column;` with the grid wrapper taking `flex: 1; min-height: 0; overflow: auto;`—compact title/toolbar (~40px) + conditional feedback banner (~36–40px) + formula bar (~32px) + column headers (~36–42px) + body rows (~34–38px each) + optional Totals row (~38px) + bottom status bar (~32px). Verify the final visible row clears the Totals border cleanly and right-edge text/shortcut hints never clip at `1280px`.
- Keep column widths matched to data length so identifiers read cleanly, headers never collide, numeric values never wrap mid-number, and one short text/notes column absorbs remaining width.
- On skipped read-only numeric cells, place any `"Skipped"` marker or lock glyph cleanly on the **left** side of the cell so right-aligned tabular figures stay aligned along the right edge without nested double borders.
- Use neutral, crisp system fonts (`system-ui, -apple-system, sans-serif` with `font-variant-numeric: tabular-nums`) and ensure all text meets readable contrast (~4.5:1 for normal text).
