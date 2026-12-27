Assuming a desktop CAD top toolbar at standard `24×24px` icon size for structural engineers, here is the clean split and the bar engineering needs to meet.

### 1. Safe to keep icon-only (5 controls)
These are near-universal utility conventions that users decode on first sight:
1. **Search** (magnifier)
2. **Undo** (curved left arrow)
3. **Redo** (curved right arrow)
4. **Settings** (gear)
5. **Close** (`×`)

### 2. Must keep visible text labels (5 controls)
6. **Shear Moment Diagram**
7. **Load Path Trace**
8. **Section Modulus**
9. **Gusset Plate**
10. **Clash Check**

**Why:** An icon without a label is a memory test. Domain-specific, multi-word structural engineering commands have no universal symbol, and several of these sit conceptually close together (e.g., *Shear Moment Diagram* vs. *Load Path Trace*, or *Section Modulus* vs. *Gusset Plate*). Stripping their labels forces engineers to hover-hunt across the toolbar and slows down scanning.

* **Space-saving alternative:** If horizontal room is genuinely tight, group lower-frequency domain tools into a **labeled dropdown or overflow menu** (or keep a clean, visible short label) instead of deleting labels to cram 10 bare icons onto one bar.
* **Note on markup:** For labeled buttons, put `aria-hidden="true"` on the accompanying SVG so screen readers announce the visible button text once rather than duplicating it.

---

### 3. Minimum floor for the 5 icon-only controls
Even universal bare icons must ship with all four of these:
* **Accessible name:** Put `aria-label` (or visually hidden text) on the `<button>`, and `aria-hidden="true"` on the `<svg>`.
* **Fast tooltip + shortcut:** Show a prompt tooltip on both **pointer hover and keyboard focus** with the action name and keyboard shortcut (e.g., `Undo (⌘Z)`, `Search (⌘K)`).
* **Comfortable hit target:** Give the button a full clickable target area (e.g., `32×32px`–`40×40px` on desktop, `44×44px` if touch/tablet is supported)—never just the raw `24×24px` glyph.
* **State & contrast:** Use `currentColor` so icons inherit theme/disabled/active states cleanly, meet at least `3:1` non-text contrast, and keep a clear keyboard focus indicator.

---

### 4. Quick 5-person comprehension check (before ever stripping a custom label)
If engineering still wants to test removing a label from a custom domain icon, run this lightweight check before shipping:
1. **Recruit ~5 target users** (structural engineers who have not seen the icon drafts).
2. **Free-naming test (in isolation):** Show each candidate icon alone at actual toolbar size (`24×24px`) with no label and ask: *"What do you think clicking this does?"*
3. **Matching test (in context):** Show the full toolbar strip of candidate icons alongside the list of real command names and ask participants to match each command to its icon—watching specifically for hesitation or swaps between neighboring icons.
4. **Decision rule:** **Keep the visible text label unless first-sight recognition is near-unanimous without hints.** If power users later ask for a denser workspace, offer an opt-in "Compact / Icon-only" toolbar preference rather than making unlabeled domain icons the default.
