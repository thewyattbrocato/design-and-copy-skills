Here is the clear split for Quarry CAD’s top toolbar, the minimum bar for the icon-only controls, and how to test any custom engineering icon before ever removing its label.

---

### 1. Safe to keep icon-only (Controls 1–5)
These five are near-universal interface conventions that users recognize on sight without a memory test:
1. **Search** (magnifying glass)
2. **Undo** (curved left arrow)
3. **Redo** (curved right arrow)
4. **Settings** (gear)
5. **Close** (`×`)

---

### 2. MUST keep visible text labels (Controls 6–10)
These five are specialized, domain-specific structural engineering commands with no universal cross-app glyph:
6. **Shear Moment Diagram**
7. **Load Path Trace**
8. **Section Modulus**
9. **Gusset Plate**
10. **Clash Check**

**Why:** Stripping labels from specialized commands turns the toolbar into a memory test where users have to hover-hunt across buttons to avoid triggering the wrong analysis or modeling tool—especially when neighboring concepts (like *Shear Moment Diagram*, *Load Path Trace*, and *Section Modulus*) are closely related.

- **Accessibility note for labeled buttons:** Pair each visible text label with its icon and set `aria-hidden="true"` on the decorative `<svg>` so screen readers announce the button label cleanly without duplication.
- **If horizontal space is tight:** Don't delete labels to cram 10 bare icons onto one row. Instead, group lower-frequency domain commands into a labeled dropdown (e.g., *Analysis* or *Checks*) or a labeled overflow menu.

---

### 3. Minimum accessibility & tooltip floor for the icon-only controls (1–5)
Even universal bare icons must meet this baseline:
- **Accessible name:** Put an explicit `aria-label` (or visually hidden text) on each `<button>` (e.g., `aria-label="Settings"`), and mark the inner `<svg>` `aria-hidden="true"` so assistive tech announces the control cleanly.
- **Fast tooltip + shortcut:** Display a tooltip promptly on both pointer hover **and** keyboard focus, including the command name and shortcut where applicable (e.g., `Undo (⌘Z)`, `Search (⌘K)`).
- **Hit target & contrast:** Keep a comfortable button hit area around the icon (padding the button well beyond a 20–24px glyph), maintain at least 3:1 contrast against the toolbar surface, and show a clear keyboard focus indicator.

---

### 4. Quick 5-person comprehension check (before ever stripping a custom label)
If engineering still wants to test whether a custom domain icon can stand alone, run this lightweight check first:

1. **Recruit ~5 target users:** Pick about 5 structural engineers who have **not** seen the icon drafts (not the people who designed or built them).
2. **Free-naming test (isolated):** Show each candidate icon alone at actual toolbar size (e.g., `24px`) with no text and ask: *"What do you think clicking this does?"* Note exact guesses and hesitation.
3. **Matching test (in context):** Show the full toolbar strip of candidate icons alongside the list of real command names and ask participants to match each command to an icon. Watch closely for hesitation or swaps between neighbors (e.g., mixing up *Shear Moment Diagram* and *Load Path Trace*).
4. **Decision rule:** Keep the visible text label unless recognition is near-unanimous without hints. Any consistent hesitation or neighbor confusion means the label stays.
