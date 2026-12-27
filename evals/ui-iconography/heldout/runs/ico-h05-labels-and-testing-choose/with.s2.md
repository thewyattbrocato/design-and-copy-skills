*Assumption: desktop CAD top toolbar with `24×24` icons used by structural engineers.*

### 1. The Split: Icon-Only vs. Visible Labels

**Safe to keep icon-only (universal conventions):**
1. **Search** (magnifier)
2. **Undo** (left-curved arrow)
3. **Redo** (right-curved arrow)
4. **Settings** (gear)
5. **Close** (`×`)

These five rely on near-universal cross-platform metaphors that pass first-time decoding without forcing users to memorize custom symbols.

**MUST keep visible text labels (domain-specific commands):**
6. **Shear Moment Diagram**
7. **Load Path Trace**
8. **Section Modulus**
9. **Gusset Plate**
10. **Clash Check**

These are specialized, multi-word structural engineering commands with no universal icon standard. Stripping their labels turns the toolbar into a guessing game where users have to hover every button to tell neighboring analysis and detailing tools apart.

**If horizontal space is tight:** Don't delete labels to cram 10 bare icons onto one row. Instead, keep the highest-frequency domain actions visibly labeled and tuck secondary ones into a labeled dropdown (e.g., **Analysis ▾**) or an overflow menu. On labeled buttons, set `aria-hidden="true"` on the icon SVG so screen readers don't double-read it.

---

### 2. Accessibility & Tooltip Floor for Icon-Only Controls

Even the 5 universal icon-only buttons still require a baseline to stay usable and accessible:

- **Programmatic accessible name:** Put an explicit `aria-label` (or visually hidden text) on each `<button>` (e.g., `aria-label="Settings"`), and mark the inner `<svg>` `aria-hidden="true"`.
- **Fast tooltip + shortcut:** Show a low-delay tooltip on both **hover and keyboard focus** that includes the label and shortcut where applicable (e.g., `Undo (⌘Z)`, `Search (⌘K)`).
- **Hit target & focus state:** Give each icon a comfortable clickable target (not just the `24×24` glyph bounds) with a clear visible focus ring for keyboard navigation.
- **Contrast & `currentColor`:** Use `stroke="currentColor"` / `fill="currentColor"` so icons inherit theme and disabled/hover states cleanly and maintain legible non-text contrast against the toolbar background.

---

### 3. Quick 5-Person Comprehension Check

Before ever removing a visible label from a custom domain icon (even for power-user tools), run a lightweight 15-minute check:

1. **Recruit ~5 target users** (structural engineers) who have **not** seen the icon drafts—never test with the team that designed them.
2. **Free-naming test (isolated):** Show each candidate icon alone at actual toolbar size (`24px`) with no text and ask: *"What do you think clicking this does?"*
3. **Matching test (in context):** Show the full toolbar strip of unlabeled icons alongside the list of command names and ask participants to match each command to an icon. Watch for hesitation, hedging, or swaps between neighbors (e.g., mixing up *Shear Moment Diagram* and *Load Path Trace*).
4. **Decision rule:** Keep the visible text label unless recognition is **near-unanimous without hints** and free of neighbor confusions. If participants only get it right after eliminating other options, the icon needs its label.
