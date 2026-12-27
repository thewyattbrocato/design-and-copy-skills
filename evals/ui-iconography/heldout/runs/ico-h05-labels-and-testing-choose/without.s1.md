Here is the breakdown for Quarry CAD’s toolbar, grounded in standard UX ergonomics and WCAG 2.2 accessibility requirements.

---

### 1. Safe to Keep Icon-Only (Controls 1–5)
These five map to universal cross-platform conventions that users recognize on sight without reading:

1. **Search** (magnifying glass)
2. **Undo** (counter-clockwise curved arrow)
3. **Redo** (clockwise curved arrow)
4. **Settings** (gear / sliders)
5. **Close** (`×`)

*Caveat:* Only safe if you use the **standard glyphs** (don’t stylize them into something clever) and place them in predictable locations (e.g., Undo/Redo paired together, Close on the far right).

---

### 2. Must Keep Visible Text Labels (Controls 6–10)
These five are **domain-specific engineering operations with no universal iconography**:

6. **Shear Moment Diagram**
7. **Load Path Trace**
8. **Section Modulus**
9. **Gusset Plate**
10. **Clash Check**

**Why stripping labels here backfires:**
* **No shared visual vocabulary:** Two structural engineers asked to draw "Load Path Trace" vs. "Shear Moment Diagram" will draw completely different things—and both often end up as lines/arrows on a beam, causing lookalike collisions.
* **Hover-hunting ("mystery meat" UI):** Users end up scrubbing their cursor across the toolbar waiting for tooltips to fire, which slows down workflows far more than a slightly wider toolbar.
* **High cost of misclicks:** Running a Clash Check or opening a diagram/analysis mode interrupts flow; ambiguity erodes trust in a precision tool.

**Better ways to save space without stripping labels:**
* Use **concise 1–2 word labels** next to or below the icon (e.g., `Shear/Moment`, `Load Path`, `Sec. Modulus`, `Gusset`, `Clash Check`).
* **Group related tools** under a labeled dropdown/split-button (e.g., an `Analysis ▾` menu for Shear Moment, Load Path, and Section Modulus).
* Use a **responsive overflow (`More ▾`)** at narrow viewport widths instead of hiding labels for everyone.
* If power users want a minimal bar, offer an **opt-in "Compact / Hide labels" preference** that defaults to **Off**.

---

### 3. Minimum Accessibility & Tooltip Floor for Icon-Only Controls
Even for the five universal icons, removing visible text requires a strict baseline:

* **Accessible name:** Every button needs a programmatic name (`aria-label` or native accessibility label) that matches its tooltip text so screen readers and voice-control users (WCAG 2.5.3) can invoke it reliably.
* **Hover *and* keyboard-focus tooltips:** Tooltips must appear on both mouse hover and keyboard focus, include the shortcut if one exists (e.g., `Undo (⌘Z)`), and follow WCAG 1.4.13 (dismissible via `Esc`, hoverable, and persistent until dismissed or focus/hover leaves).
* **Contrast & focus visibility:** Icon strokes/fills must meet at least **3:1 contrast** against the toolbar background (WCAG 1.4.11), with a clearly visible focus ring on keyboard navigation.
* **Target size & spacing:** At least **24×24 px** minimum hit area (WCAG 2.5.8 AA), ideally **32–40 px** for comfortable mouse/trackpad use in a CAD environment.
* **Clear disabled states:** Undo/Redo must expose disabled state both visually and programmatically (`disabled` / `aria-disabled="true"`) when the history stack is empty.
* **Touch/stylus fallback:** Remember that hover tooltips do not exist on touchscreens—if Quarry CAD runs on tablets, verify that icon-only controls remain unambiguous without hover.

---

### 4. Quick Comprehension Check Before Stripping Any Custom Icon Label
If engineering pushes to make a domain icon unlabeled later, run a **1-day Icon Comprehension Check** with **8–10 target structural engineers** (not internal staff; include both new and regular users):

1. **Part A — Isolated meaning (Guessability):**
   Show each candidate icon *by itself* with no label (e.g., in a 5-minute Figma prototype, Maze test, or simple form) and ask: *"What do you think this button does in Quarry CAD?"*
2. **Part B — In-context findability (Discriminability):**
   Show the full unlabeled toolbar and give task prompts (e.g., *"Click the tool you would use to verify whether two steel members intersect"*). This catches icons that look fine alone but get confused with neighbors (like *Shear Moment* vs. *Load Path*).
3. **Score against a hard ship gate:**
   * **Pass threshold:** **≥ 85% accurate recognition** (the ISO 9186 / standard UX benchmark) **and < 5% critical confusions** (clicking a different analysis/modeling tool thinking it's the target).
   * **Fail:** Anything below 85%—or any pair of icons that users swap—**keeps its visible label**.

This turns the debate from aesthetic opinion ("looks sleek") into a fast, objective bar that both product and engineering can agree on.
