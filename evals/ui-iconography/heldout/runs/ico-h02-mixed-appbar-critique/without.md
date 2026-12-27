Here is a worst-first ranking of the icon issues in Copperleaf Studio, along with concrete fixes for each.

---

### 1. Bare 20px icons with no visible labels or hover tooltips (Worst — Critical usability & safety failure)
**Why it’s #1:** Domain-specific audio operations (*Ripple Delete*, *Auto-Level*, *Normalize*, *Export Stems*) have no universally recognized icon conventions. Without labels or tooltips, users cannot learn the interface, cannot distinguish abstract audio processes, and risk triggering destructive or timeline-shifting actions (*Ripple Delete*) by trial and error. Adjacent 20px bare icons also invite misclicks and fail basic accessibility if they lack programmatic names.

**Concrete fixes:**
- **Show visible text labels** on the main toolbar for non-obvious and high-impact actions—at minimum *Ripple Delete* and *Export Stems*, and ideally short labels for all six (`Split`, `Ripple Delete`, `Auto-Level`, `Normalize`, `Fade`, `Export Stems`) in a compact icon+label button layout (e.g., 32–36px tall buttons with 8px spacing).
- **Group related controls** with subtle dividers so the bar scans by workflow:
  - *Edit:* `Split`, `Ripple Delete`
  - *Audio:* `Auto-Level`, `Normalize`, `Fade`
  - *Output:* `Export Stems` (styled as a distinct secondary/primary button on the right)
- **Add tooltips on hover and keyboard focus** for every button, showing the **action name, keyboard shortcut, and a brief effect hint** (e.g., `Ripple Delete (⇧⌫) — Delete selection and close gap`).
- **Enforce accessible names and hit targets:** Give every button an explicit label (`aria-label` if text is hidden in narrow viewports) and at least a 32×32px clickable target even when the glyph is 20px.

---

### 2. Four of six adjacent icons are "square box + tiny waveform" lookalikes (Severe recognition & scanability failure)
**Why it’s #2:** Even after adding tooltips, icons exist to enable instant visual recognition and muscle memory. Putting four neighboring tools inside identical square boxes with microscopic squiggles forces identical outer silhouettes; at 20px, the brain cannot tell them apart without reading or hovering every time.

**Concrete fixes:**
- **Drop the bounding box** on all four icons. Removing the outer frame reclaims ~30–40% of the 20px canvas and lets each icon have a distinct silhouette.
- **Assign distinct, literal metaphors** so no two neighbors share a shape:
  - **Split Clip:** A vertical cut line (or razor/scissors) slicing cleanly across a simple horizontal bar—no waveform squiggles.
  - **Ripple Delete:** A trash/delete mark paired with a left-pointing collapse arrow (`←|`) to signal that the gap closes.
  - **Auto-Level:** Two or three vertical bars/sliders aligning to a dashed horizontal center line (representing balanced volume across speakers).
  - **Normalize:** A single peak/bar with an upward arrow hitting a solid top ceiling line (representing scaling to a target peak/LUFS cap).
  - **Fade Curve:** A clean ramp/Bezier curve triangle (e.g., sloping up from bottom-left to top-right with a curve handle)—zero squiggles, zero box.
  - **Export Stems:** Stacked horizontal layers/tracks with an outward-pointing export arrow.
- **Run a squint test at 100% zoom:** Every adjacent icon should be identifiable by its outer contour alone.

---

### 3. Shrinking detailed 24px SVGs via CSS to 12px track-list status badges (Complete legibility failure)
**Why it’s #3:** Icons are not infinitely scalable downward. Shrinking a 24px SVG with 1px–1.5px strokes to 12px halves the stroke width to sub-pixel values (0.5px–0.75px), causing browser anti-aliasing to collapse interior lines into unreadable grey smudges. The track list ends up displaying visual noise instead of status.

**Concrete fixes:**
- **Never CSS-scale 24px toolbar SVGs to 12px.** Decouple track-list status indicators from toolbar icons.
- **Use a dedicated 12–16px micro-icon set** drawn explicitly on a 12×12 or 16×16 pixel grid: limit each glyph to 1–2 bold shapes (solid fills or ≥1.5px strokes, no enclosed interior detail).
- **Prefer compact text pills/chips in the track list** for audio-processing states (e.g., `LVL`, `NORM`, `FADE` or `Auto-Level` in a 16–18px high subtle pill with a tooltip showing exact settings like `-16 LUFS`). Text abbreviations at 10–11px are dramatically more legible and unambiguous than 12px icons.

---

### 4. Mixing a 1px sharp-corner outline pack with chunky solid-filled icons (Hierarchy & state-signaling breakdown)
**Why it’s #4:** Mixing two incompatible icon styles does more than look unpolished—it breaks visual hierarchy. Heavy solid icons visually dominate and read as "active," "selected," or "primary" even when they aren't, while 1px hairline icons fade out on standard-DPI screens. It also removes your ability to use outline vs. filled styles to communicate toggle states.

**Concrete fixes:**
- **Standardize on a single icon family** across both the toolbar and sidebar (e.g., Lucide, Phosphor, Tabler, or a custom set built to one spec).
- **Lock one optical specification:**
  - **Grid:** 20×20px (or 24×24px) with consistent 2px internal padding.
  - **Stroke weight:** **1.5px** (more legible than 1px on non-Retina displays, cleaner than chunky fills in dense audio UIs).
  - **Geometry:** Consistent corner radius and stroke caps/joins (e.g., `round` caps/joins with a 1.5–2px radius).
- **Reserve fill vs. outline strictly for state:** Use outline icons for default/inactive tools, and use a filled icon (or a subtle tinted background pill) exclusively to indicate an active mode or enabled effect.
