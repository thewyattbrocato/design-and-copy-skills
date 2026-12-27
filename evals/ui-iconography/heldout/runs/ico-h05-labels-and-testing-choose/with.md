Stripping labels from all 10 controls would turn the structural-engineering half of Quarry CAD’s toolbar into a mystery-meat guessing game. Split the bar into two tiers instead:

### 1. Safe to stay icon-only (universal conventions)
These five have near-universal cross-app conventions and can drop visible labels safely:
1. **Search** (magnifier)
2. **Undo** (curved arrow left)
3. **Redo** (curved arrow right)
4. **Settings** (gear)
5. **Close** (`×`)

### 2. Must keep visible text labels (domain-specific commands)
These five are specialized structural-engineering actions with no universal symbol and must retain visible labels:
6. **Shear Moment Diagram**
7. **Load Path Trace**
8. **Section Modulus**
9. **Gusset Plate**
10. **Clash Check**

*Notes for these five:*
- Mark each button’s accompanying icon `aria-hidden="true"` so screen readers read only the visible button label.
- **If horizontal space is tight:** don’t delete labels to cram all 10 buttons onto one row. Keep visible labels on the highest-frequency commands and move secondary ones into a labeled dropdown (e.g., *Analysis* or *Detailing*) or overflow menu.

---

### 3. Accessibility & tooltip floor for the icon-only controls (1–5)
Even universal bare icons require this baseline:
- **Accessible name:** Put a clear `aria-label` on the `<button>` (e.g., `aria-label="Undo"`) and `aria-hidden="true"` on the inner `<svg>`.
- **Fast tooltip + shortcut:** Trigger a low-delay tooltip on both hover and keyboard focus showing the action name and keyboard shortcut (e.g., `Search (⌘K)`, `Undo (⌘Z)`).
- **Hit target & focus:** Keep a comfortable interactive hit target (not just the `24×24px` glyph—typically at least `32×32px` on desktop, `44×44px` if touch is supported) and a clear keyboard focus indicator.
- **Contrast & theming:** Use `currentColor` on the SVG so icon contrast (at least 3:1 against the toolbar surface) stays consistent across hover, disabled, and dark/light themes.

---

### 4. Quick comprehension check before ever removing a custom icon’s label
If engineering wants to test whether a high-frequency domain icon can stand alone in the future, run a **5-person comprehension check** first:

1. **Recruit ~5 target users** (structural engineers who haven’t seen the icon drafts).
2. **Free-naming test (isolated):** Show each candidate icon alone at actual toolbar size (e.g., `24px`) with no label and ask: *"What do you think clicking this does?"* Note first guesses and hesitation.
3. **Matching test (in context):** Show the full toolbar strip next to the list of real task names and ask participants to match each task to its icon. Watch specifically for swaps between neighboring domain tools (e.g., *Shear Moment Diagram* vs. *Load Path Trace*, or *Section Modulus* vs. *Gusset Plate*).
4. **Decision rule:** Keep the visible text label unless recognition is near-unanimous without hints.
