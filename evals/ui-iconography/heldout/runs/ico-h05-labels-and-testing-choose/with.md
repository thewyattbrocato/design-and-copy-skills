Here is the decisive split for Quarry CAD’s top toolbar, the minimum floor for the bare icons, and the test to run before ever removing a label from a domain tool.

### 1. Safe to stay icon-only (5 controls)
These rely on near-universal software conventions—users recognize them on sight without a memory test:
1. **Search** (magnifier)
2. **Undo** (curved left/counter-clockwise arrow)
3. **Redo** (curved right/clockwise arrow)
4. **Settings** (gear)
5. **Close** (`×`)

### 2. MUST keep visible text labels (5 controls)
These are abstract, multi-word structural engineering commands with no universal icon convention:
6. **Shear Moment Diagram**
7. **Load Path Trace**
8. **Section Modulus**
9. **Gusset Plate**
10. **Clash Check**

**Why:** Stripping labels here creates a mystery-meat toolbar where engineers have to hover across buttons to guess what they do. Several of these also sit conceptually close together (analysis outputs vs. load paths vs. section properties), making neighboring silhouettes easy to mix up under time pressure.

**How to handle engineering’s space constraint:** If horizontal space is genuinely tight, keep the highest-frequency engineering commands visibly labeled on the bar and group secondary commands into a **labeled dropdown or overflow menu** (e.g., `Analysis ▾` or `More ▾`) instead of deleting labels to cram 10 bare icons across the top. For every visibly labeled button, mark its accompanying icon `aria-hidden="true"` so screen readers announce the label once cleanly.

---

### 3. Minimum accessibility & tooltip floor for the 5 icon-only controls
Even universal icons fail without these four baselines:
- **Accessible name:** Put a clear `aria-label` (or visually hidden text) on the `<button>`, and set `aria-hidden="true"` on the `<svg>` inside it.
- **Fast tooltip with shortcut:** Show a low-delay tooltip on both **hover and keyboard focus** that states the action name plus its shortcut (e.g., `Undo (⌘Z)`, `Redo (⇧⌘Z)`, `Search (⌘K)`).
- **Comfortable hit target:** Keep the clickable button target generously sized (e.g., at least `32×32px` on a dense desktop CAD bar, or `44×44px` on touch devices), even if the SVG glyph is `20px`–`24px`.
- **Contrast, focus, and state:** Style strokes/fills with `currentColor` so hover, active, disabled, and dark/light themes stay consistent, meet at least 3:1 non-text contrast against the toolbar surface, and show a clear keyboard focus ring.

---

### 4. Quick 5-person comprehension check (gate before stripping any custom label)
Before engineering ever removes a label from a custom CAD icon (or when choosing between candidate metaphors), run this 15-minute check:

1. **Recruit ~5 structural engineers** from your target user base who have **not** seen the icon drafts.
2. **Free-naming test (in isolation):** Show each candidate icon alone at actual toolbar size (e.g., `24px`) with no text and ask: *"What do you think clicking this does?"* Note first guesses and hesitation.
3. **Matching test (in context):** Show the full toolbar strip of unlabeled icons alongside the list of Quarry CAD command names and ask participants to match each command to its icon. Watch specifically for swaps between neighbors (e.g., confusing *Shear Moment Diagram* with *Load Path Trace*).
4. **Decision rule:** **Keep the visible text label unless recognition is near-unanimous without hints.** If participants hesitate, guess wrong, or swap neighboring icons, the icon cannot stand alone—keep the label or move the command into a labeled menu.
