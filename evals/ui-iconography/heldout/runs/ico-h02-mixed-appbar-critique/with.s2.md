*Assumptions: desktop browser UI targeting podcast editors on a standard `24×24` primary icon grid (scaled to `20px` in the toolbar) and `12px–16px` compact status indicators in the track list.*

### 1. Worst: 6 bare domain-specific toolbar icons with no labels or tooltips
**Why it fails:** `Split Clip`, `Ripple Delete`, `Auto-Level`, `Normalize`, `Fade Curve`, and `Export Stems` are specialized audio-editing commands—not universal conventions (unlike Play/Pause, Mute, or Undo). Shipping them bare without labels or tooltips turns the main toolbar into a memory test where newcomers cannot decode controls on first sight and a wrong click on **Ripple Delete** destructively shifts the timeline.

**Concrete fixes:**
- **Add visible text labels** to all six domain-specific buttons, and put `aria-hidden="true" focusable="false"` on each `<svg>` so screen readers do not double-announce.
- **Add fast tooltips with keyboard shortcuts** on every control, and keep comfortable button hit targets (e.g., `>= 32px` height with horizontal padding rather than bare `20px` targets).
- **Group secondary commands if horizontal space is tight** instead of stripping labels—for example, keep high-frequency timeline actions (`Split`, `Ripple Delete`, `Fade`) visible on the bar, tuck `Auto-Level` and `Normalize` into a labeled **Leveling** dropdown, and move `Export Stems` into a labeled primary header/export button.
- **Keep universal transport controls bare** (Play/Pause, Skip, Mute, Undo/Redo) with `aria-label` and fast tooltips so the bar stays uncluttered.
- **Gate any future label removal** behind a 5-person comprehension check (free-naming at actual size + matching against the full toolbar); keep the label unless recognition is near-unanimous without hints.

---

### 2. Second worst: Four adjacent icons share the exact same box-with-waveform silhouette
**Why it fails:** Even once users learn what the commands do, fast group scanning relies on distinct outer contours. Drawing `Split Clip`, `Auto-Level`, `Normalize`, and `Fade Curve` as four nearly identical squares with tiny squiggly lines inside forces the eye to stop and parse interior pixels on every scan.

**Concrete fixes:**
- **Strip the enclosing square boxes** and give every neighboring toolbar icon a distinct outer silhouette built from 1–3 simple geometric primitives, verified as a solid silhouette at `24px`:
  - **Split Clip:** vertical cut/blade line separating two open clip halves with a clear center gap (vertical split contour).
  - **Fade Curve:** an open diagonal/quarter-arc ramp curve with no box frame (triangular/curved ramp contour).
  - **Auto-Level:** horizontal balance bars or slider notches around a center target line (wide horizontal contour).
  - **Normalize:** vertical level bars reaching a crisp top ceiling line with an upward arrow/cap (top-bounded vertical contour).
  - **Ripple Delete / Export Stems:** ensure their outer contours also differ from the four above (e.g., collapse-arrows + trash/cut for Ripple Delete; stacked layers + outward arrow for Export Stems).
- **Eliminate micro-waveforms:** never rely on 6–8 tiny zig-zag peaks to carry meaning at `20px–24px`.

---

### 3. Third worst: Detailed 24px SVGs CSS-shrunk to 12px track-list badges
**Why it fails:** Scaling a detailed `24×24` SVG down to `12px` via CSS halves stroke weights onto sub-pixel boundaries and collapses interior gaps into grey smudges, destroying scannability in the episode track list.

**Concrete fixes:**
- **Stop using detailed object icons below `14px`.** For `12px` track-list status indicators, replace the shrunk SVGs with ultra-simple geometric marks (status dot, tiny check, clean diagonal mute slash) or short text status pills (e.g., `Leveled`, `Faded`).
- **If an icon is genuinely needed in compact rows, size it to `16×16` with a dedicated simplified SVG (`viewBox="0 0 16 16"`):**
  - Use `1px` live padding (`14×14` live area).
  - Snap strokes to pixel-aligned coordinates at `1.25px`–`1.5px` instead of CSS-scaled hairlines.
  - Remove secondary interior lines and keep `>= 1.5px` gaps between opposing strokes so paths never fuse.

---

### 4. Fourth worst: Mixed 1px sharp-outline and chunky solid-filled icon packs
**Why it fails:** Mixing hairline sharp outlines with heavy solid fills breaks visual hierarchy—chunky filled icons falsely read as active or primary controls, `1px` strokes look too frail next to standard UI label weights, and the toolbar/sidebar feels stitched together from unrelated apps.

**Concrete fixes:**
- **Consolidate onto one icon family** across the toolbar and sidebar:
  - **One `viewBox` and optical keyline grid:** standardize on `24×24` with `2px` safe padding (`20×20` live area), using optical keylines so visual mass matches across shapes (`18×18` square, `20×20` circle, `20×16` horizontal rect, `16×20` vertical rect, peaks to `20px` for triangles/diagonals).
  - **One stroke grammar:** lock a single stroke weight (`1.5px` or `2px` at `24×24`, matched optically to adjacent UI text weight), one `stroke-linecap` and `stroke-linejoin` pair (e.g., both `round` or both `miter`/`square`), and one corner-radius scale. Reserve solid fills strictly for an intentional **active/selected** state if you want an outline-to-fill toggle—never mix packs across peer icons.
  - **Use `currentColor`:** enforce `stroke="currentColor" fill="none"` (or `fill="currentColor"` for a filled family) with zero hardcoded hex colors so hover, disabled, error, and dark-mode studio themes inherit cleanly via CSS.
  - **One modifier rule (if adding states like lock/add/mute):** place corner modifiers in a single fixed slot (bottom-right) with a `1.5px`–`2px` path knockout or `<mask>` (never a hardcoded white background fill), and use a clean diagonal slash with a parallel knockout for off/muted states.
