*Assumptions: desktop browser UI targeting podcast creators/editors, standardizing on a `24×24` base icon grid (`20px`–`24px` display) for toolbar/sidebar controls and `<14px` indicators for dense track-list rows.*

---

### 1. Bare, unlabeled domain-specific toolbar commands with no tooltips (Worst)

**Why it fails:** `Split Clip`, `Ripple Delete`, `Auto-Level`, `Normalize`, `Fade Curve`, and `Export Stems` are specialized audio-editing operations—not universal conventions—and `Ripple Delete` is destructive (removes audio and shifts downstream clips). Stripping both visible labels and tooltips turns the main toolbar into a memory test where newcomers cannot decode controls on first sight and returning users risk misclicks.

**Concrete fixes:**
- **Show visible text labels** beside all six toolbar commands, and set `aria-hidden="true"` and `focusable="false"` on each `<svg>` so screen readers don't double-announce.
- **Add fast hover tooltips with keyboard shortcuts** (e.g., `Split Clip (S)`, `Ripple Delete (⇧⌫)`) and ensure comfortable button hit targets (not bare `20×20` hit areas).
- **Manage horizontal space with grouping, not label deletion:** If all six labeled buttons don't fit comfortably, keep the highest-frequency editing actions visible with labels (`Split`, `Ripple Delete`, `Fade`) and group secondary processing/output actions into labeled dropdowns (e.g., `Levels ▾` for Auto-Level/Normalize, `Export ▾` for Export Stems).
- **Reserve bare icons strictly for universal controls** elsewhere in the editor (Play/Pause, Skip, Mute, Undo/Redo, Search, Settings), each with `aria-label` on the `<button>` and a fast tooltip.
- **Gate any future label removal on a 5-person comprehension check:** Run a quick free-naming test (each icon alone at actual size) and an in-context matching test (full toolbar against the 6 task names); keep the visible label unless recognition is near-unanimous without hints.

---

### 2. Four neighboring icons share the same square-box silhouette

**Why it fails:** Drawing `Split Clip`, `Auto-Level`, `Normalize`, and `Fade Curve` as identical square boxes with tiny squiggly waveforms inside breaks **fast group scanning**. Even after users memorize the toolbar, peripheral vision relies on outer contour; four matching boxes force users to stop and squint at interior pixels to distinguish adjacent tools.

**Concrete fixes:**
- **Remove the enclosing square frames** and give each of the six neighboring actions a distinct outer silhouette using 1–3 simple geometric primitives:
  - **Split Clip:** Open vertical cut/playhead line splitting a horizontal clip bar with a clear center gap (vertical-cross silhouette).
  - **Auto-Level:** Horizontal level bars or compact fader sliders converging toward a center target line (open horizontal/bar silhouette).
  - **Normalize:** Single bold triangular peak reaching a flat horizontal ceiling bar with a small upward arrow (peak + top-ceiling silhouette).
  - **Fade Curve:** Open rising/falling curved ramp wedge with a single curve handle (diagonal wedge silhouette).
  - **Ripple Delete:** Open gap-collapse arrows pulling inward toward a delete mark (inward-arrow silhouette).
  - **Export Stems:** Stacked horizontal track bars with a single outward exit arrow (stacked-lines + arrow silhouette).
- **Run a solid-silhouette check at `20px`–`24px`:** Fill each candidate shape solid black; if two neighbors still read as the same outer blob, redesign the contour before polishing details.

---

### 3. CSS-shrinking detailed 24px SVGs down to 12px track-list badges

**Why it fails:** Scaling a detailed `24×24` SVG to `12px` via CSS halves strokes onto sub-pixels and collapses narrow interior gaps into grey smudges, making track-list status indicators illegible.

**Concrete fixes:**
- **Stop using detailed object icons below `14px`:** In the `12px` episode track-list status slot, replace the shrunk SVGs with either ultra-simple geometric indicators (a status dot, crisp checkmark, or single tiny symbol) or short text pills (e.g., `Normalized`, `Auto`, `Faded`).
- **Create dedicated `16×16` variants where compact icons are actually needed:** If dense rows or chips ever use `16px` icons, draw separate `viewBox="0 0 16 16"` SVGs (`1px` live padding / `14×14` live area, pixel-aligned `1.25px`–`1.5px` strokes, minimum `1.5px` gaps, stripped interior detail) rather than CSS-scaling `24px` paths.

---

### 4. Mixed icon families (1px sharp outlines beside chunky solid fills)

**Why it fails:** Pairing `1px` sharp-corner outlines with chunky solid fills breaks visual weight and hierarchy—solid icons falsely read as active or primary while `1px` hairlines look faint or disabled, making the toolbar and sidebar feel stitched together from mismatched parts.

**Concrete fixes:**
- **Standardize on one icon family and optical grid:** Use a single `viewBox="0 0 24 24"` with `2px` safe padding (`20×20` live area) and optical keylines so shapes match in perceived weight (`18×18` square, `20×20` circle, `20×16` horizontal rectangle, `16×20` vertical rectangle; nudge asymmetric shapes like Play triangles ~`1px` optically).
- **Lock one stroke and corner grammar:** Pick one stroke weight (`1.5px` or `2px` at `24×24`, matched optically to adjacent UI text—retire the `1px` hairlines), one `stroke-linecap` (`round` or `square`), one `stroke-linejoin` (`round` or `miter`), and one corner-radius scale. Use solid fills only if your chosen family ships a matched filled set reserved intentionally for active/selected states.
- **Enforce `currentColor` hygiene:** Replace any hardcoded hex values with `stroke="currentColor" fill="none"` (or `fill="currentColor"` for filled states) so hover, disabled, active, and dark-mode states inherit cleanly from CSS.
