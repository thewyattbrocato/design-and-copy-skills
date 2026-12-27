Here is the split for Quarry CAD’s top toolbar, the minimum bar for the icon-only controls, and a lightweight test protocol before you ever remove a domain label.

*(Assuming a standard desktop CAD toolbar at ~`20–24px` icon size.)*

---

### 1. Safe to stay icon-only (1–5)
These five are near-universal utility conventions that users decode on first sight without a memory test:

1. **Search** (magnifier)
2. **Undo** (curved left/counter-clockwise arrow)
3. **Redo** (curved right/clockwise arrow)
4. **Settings** (gear)
5. **Close** (`×`)

---

### 2. MUST keep visible text labels (6–10)
These five are technical, multi-word structural engineering commands with no universal icon convention:

6. **Shear Moment Diagram**
7. **Load Path Trace**
8. **Section Modulus**
9. **Gusset Plate**
10. **Clash Check**

**Why:** Stripping labels from specialized domain tools turns the toolbar into a hover-and-guess memory test, slows down scanning between related structural workflows, and increases mis-clicks.

- **Space-saving alternative:** If horizontal space is genuinely tight, group lower-frequency domain tools into a labeled dropdown or overflow menu (for example, an **Analysis** or **Detailing** menu) rather than deleting labels to cram 10 bare icons onto one bar.
- **Markup detail:** On these labeled buttons, set `aria-hidden="true"` on the icon SVG so screen readers announce the visible label cleanly without duplication.

---

### 3. Accessibility & tooltip floor for the icon-only controls (1–5)
Even universal icons need a baseline floor to stay usable for keyboard, assistive-tech, and low-vision users:

- **Accessible name:** Put an explicit `aria-label` (or visually hidden text) on each `<button>` (e.g., `aria-label="Search"`, `aria-label="Undo"`) and mark the inner `<svg>` `aria-hidden="true"`.
- **Fast tooltip + shortcut:** Trigger a prompt tooltip on both pointer hover and keyboard focus (`:focus-visible`) showing the name and keyboard shortcut where one exists (e.g., `Undo (⌘Z)`, `Redo (⇧⌘Z)`). Don't rely on tooltips as the sole accessible name.
- **Hit target & focus:** Give each button a comfortable interactive target (at least `32×32px` for dense desktop toolbars, `40–44px` if touch/tablet is in scope) even if the glyph is `20–24px`, plus a clear keyboard focus ring.
- **Contrast & theming:** Use `currentColor` on strokes/fills so icons inherit button state and theme colors cleanly, meeting at least 3:1 contrast against the toolbar surface.

---

### 4. Quick 5-person comprehension check (before stripping any custom label)
If engineering pushes to make a custom domain icon bare later, run this 15-minute gate first:

1. **Recruit ~5 structural engineers** (or target users) who have **not** seen the icon drafts.
2. **Free-naming test (isolated):** Show each candidate icon by itself at actual rendered size (`24px` or your toolbar size) with no text and ask: *"What do you think clicking this does?"* Note exact guesses and hesitation.
3. **Matching test (in context):** Show the full toolbar strip alongside the list of real command names and ask participants to match each command to an icon. Watch for process-of-elimination guessing or swaps between neighboring icons (e.g., mixing up *Shear Moment Diagram* and *Load Path Trace*).
4. **Decision rule:** Keep the visible text label unless first-time recognition is near-unanimous with no hints and no neighbor swaps. If users only figure it out by elimination, the label stays.
