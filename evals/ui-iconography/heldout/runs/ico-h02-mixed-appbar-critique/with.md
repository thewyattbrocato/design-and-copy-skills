*Assuming desktop browser editing for both occasional and repeat podcasters, with `24×24` standard icons (`20px` toolbar display) and `12px`–`16px` compact track-list indicators.*

### 1. Bare, unlabeled domain-specific toolbar commands with no tooltips (Worst)
**Why it fails:** None of the six actions (*Split Clip, Ripple Delete, Auto-Level, Normalize, Fade Curve, Export Stems*) are universal icon conventions. Without visible labels or hover tooltips, newcomers cannot decode them, *Auto-Level* vs. *Normalize* are easy to confuse, and *Ripple Delete* is destructive (shifting downstream audio on a wrong click). Bare `20px` icons also risk undersized hit targets and missing screen-reader context.

**Concrete fixes:**
- **Add visible text labels** beside all six toolbar icons (e.g., `Split`, `Ripple Delete`, `Auto-Level`, `Normalize`, `Fade`, `Export Stems`) and set `aria-hidden="true" focusable="false"` on each `<svg>` so screen readers do not double-announce.
- **Add fast hover/focus tooltips** with the full action name and keyboard shortcut (e.g., `Ripple Delete (Shift+Backspace)`).
- **Manage toolbar width without stripping labels:** If horizontal space is tight, group related lower-frequency actions into a labeled dropdown (e.g., `Levels ▾` containing *Auto-Level* and *Normalize*) or a labeled overflow menu.
- **Reserve bare icons** strictly for universal transport/utility controls (Play/Pause, Mute, Undo/Redo, Search), paired with `aria-label`, tooltips, and at least `32×32px` hit targets.
- **Test before ever removing a label:** Run a 5-person comprehension check (free-naming at actual size + matching icons to task names in context) and keep the label unless recognition is near-unanimous.

---

### 2. Four adjacent toolbar icons share the same square-box + waveform silhouette
**Why it fails:** Even with labels, repeat users scan toolbars by outer contour. Giving *Split Clip, Auto-Level, Normalize,* and *Fade Curve* identical square frames with tiny interior squiggles defeats peripheral scanning and fails the solid-silhouette legibility test at `20px`–`24px`.

**Concrete fixes:**
- **Drop the enclosing box and micro-waveforms**; redesign each control with 1–3 geometric primitives and a distinct outer silhouette:
  - **Split Clip:** Open vertical cut/razor bisecting a horizontal bar (split/notched horizontal contour).
  - **Ripple Delete:** Cut/delete mark with a leftward collapse arrow closing a gap (asymmetric directional contour).
  - **Auto-Level:** Three open vertical fader/level bars with a subtle auto spark (open vertical-bar contour).
  - **Normalize:** Horizontal ceiling line with a single vertical peak/arrow reaching it (T-bar / peak-to-ceiling contour).
  - **Fade Curve:** Open rising diagonal arc or right-triangle ramp with no outer frame (triangular/curved contour).
  - **Export Stems:** Stacked horizontal track bars with an upward-right export arrow (stepped-layers + arrow contour).
- **Silhouette check:** Preview all six icons filled solid black at `20px` side by side; no two neighbors should share the same outer shape.

---

### 3. Detailed 24px SVGs CSS-shrunk to 12px track-list status badges
**Why it fails:** CSS-scaling a `24×24` SVG down by 50% pushes strokes onto sub-pixel boundaries and collapses narrow gaps, turning interior paths into blurry grey smudges. Detailed object icons cannot read cleanly below `14px`.

**Concrete fixes:**
- **At `12px` (below `14px`), replace icons entirely** with simple geometric indicators (status dot, crisp checkmark, warning dot) or compact text pills (`Leveled`, `Norm`, `Fade`) backed by hover tooltips.
- **If compact icons are needed at `16px`**, author dedicated simplified `viewBox="0 0 16 16"` variants (`1px` safe padding, `14×14` live area, pixel-aligned `1.5px` strokes, `>=1.5px` minimum gaps, stripped interior detail) rather than CSS-scaling `24px` SVGs.

---

### 4. Mixed icon packs (1px sharp-corner outlines beside chunky solid fills)
**Why it fails:** Mixing thin sharp outlines with heavy solid fills breaks visual weight parity across the toolbar and sidebar—solid icons unintentionally read as active or higher-priority while `1px` hairlines look weak or disabled next to UI text.

**Concrete fixes:**
- **Unify onto one icon family and optical grid:** Use a single `24×24` `viewBox` with `2px` safe padding (`20×20` live area) and optical keylines (`18×18` square, `20×20` circle, `20×16` horizontal rect, `16×20` vertical rect) so shapes carry equal perceived weight.
- **Lock one stroke grammar:** Standardize on `1.5px` or `2px` stroke width (matched to adjacent UI text weight—retire the `1px` hairlines), one `stroke-linecap` and `stroke-linejoin` (e.g., both `round`), and one corner-radius scale. Use solid fills *only* as an intentional active/selected state toggle within the same family, never from a second pack.
- **Use `currentColor`:** Set `stroke="currentColor" fill="none"` with zero hardcoded hex values so hover, active, disabled, and dark/light studio themes inherit color cleanly.
