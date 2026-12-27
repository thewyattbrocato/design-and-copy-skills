The short answer: **split the toolbar in half.** The 5 universal utility controls can safely go icon-only; all 5 structural engineering tools must keep visible text labels.

---

### 1. Safe as Icon-Only (Universal Conventions)
These five have decades of cross-platform muscle memory and unambiguous, standardized metaphors:

1. **Search** — Magnifying glass
2. **Undo** — Counter-clockwise / left-curving arrow
3. **Redo** — Clockwise / right-curving arrow
4. **Settings** — Gear / cog
5. **Close** — `×`

*Layout tip:* Visually separate these utility controls from your domain tools (e.g., Undo/Redo on the left, Search/Settings/Close on the right) so the labeled engineering actions read as an intentional primary toolset rather than visual clutter.

---

### 2. Must Keep Visible Text Labels (Domain-Specific)
None of these have a universal icon standard. Without labels, even experienced structural engineers will hesitate or confuse them with adjacent CAD tools:

6. **Shear Moment Diagram** — Any chart/curve icon looks generic (could be a plot, stress graph, or deflection curve).
7. **Load Path Trace** — Abstract workflow; arrows/paths are easily misread as routing, vectors, or flow.
8. **Section Modulus** — A cross-section glyph is easily confused with *Section Cut*, *Cross-Section View*, or *Profile Library*.
9. **Gusset Plate** — A geometric plate/bracket glyph blurs into generic *Plate*, *Connection*, *Weld*, or *Detail* tools.
10. **Clash Check** — Overlapping shapes or warning badges can mean *Intersect*, *Boolean*, *Validate*, or *Error Log*.

*If horizontal space is genuinely tight:* Don't strip labels—instead, group related tools under a labeled dropdown (e.g., **Analysis ▾** for Shear Moment Diagram & Load Path Trace), move secondary tools to a contextual ribbon, or keep full labels in an overflow menu (`More ▾`).

---

### 3. Minimum Accessibility & Tooltip Floor (for Icon-Only Controls)
Icon-only doesn't mean label-free—it just means the label is hidden visually. Every icon-only button still needs:

- **Programmatic accessible name:** `aria-label` (or visually hidden text) using the exact, predictable command name (`"Undo"`, not `"Back arrow"`), which also supports voice-control users (*"Click Undo"*).
- **Hover + keyboard-focus tooltips:**
  - Trigger on both pointer hover (short ~300–500ms delay) and keyboard focus.
  - Include the keyboard shortcut when one exists (e.g., `Undo (⌘Z)` / `Search (⌘K)`).
  - Dismissible with `Esc` and hoverable without disappearing (WCAG 1.4.13).
- **Keyboard navigation & focus ring:** Reachable via keyboard (`role="toolbar"` with arrow-key roving `tabindex` or standard tab order) with a clearly visible focus indicator (≥3:1 contrast).
- **Contrast & hit target:** Icon graphics must meet ≥3:1 contrast against the toolbar background (WCAG 1.4.11). Keep clickable targets comfortable for mouse/trackpad CAD use (minimum 24×24px per WCAG 2.2 AA; 32–36px is much better on desktop).
- **Exposed state:** Properly announce disabled/toggle states (`disabled` / `aria-disabled` when Undo/Redo stacks are empty; `aria-pressed` or `aria-expanded` for Search/Settings if they toggle panels).

---

### 4. Quick Comprehension Check Before Stripping Any Custom Icon Label
If engineering ever pushes to drop a label on a custom domain icon in the future, run a **15-minute unassisted recognition test** with **5–8 structural engineers** (not people on the Quarry team, and ideally including a few newer users):

1. **Test in context, without labels or tooltips:** Show a static screenshot of the icon-only toolbar so you catch confusable neighbors (e.g., *Section Modulus* next to *Gusset Plate*).
2. **Run two quick prompts:**
   - **Labeling prompt:** Point to the icon and ask, *"What do you think this button does, and what would happen if you clicked it?"*
   - **First-click prompt:** Give a 1-sentence task (*"Check if the new brace interferes with the column"*) and record where they click first and how long they hesitate.
3. **Score strictly:**
   - **Pass:** Exact function or unambiguous synonym (*"interference/collision check"* for Clash Check).
   - **Fail:** Wrong tool, vague guess (*"some kind of graph"*), or noticeable hesitation.
4. **Apply a clear ship bar:** Require **≥85–90% unassisted comprehension** (in a 6-person test, at least 5 of 6 nail it immediately) and **0% high-cost misinterpretations**. If more than one engineer misses or pauses on an icon, **keep the text label**.
