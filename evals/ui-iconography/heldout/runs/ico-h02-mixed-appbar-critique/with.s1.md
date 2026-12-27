*Assumptions: desktop browser UI using a `24×24` primary icon grid (`20px`–`24px` display size) in the toolbar/sidebar, `16×16` for compact row icons, and `12px` for track-list status badges.*

Ranked worst-first by impact on comprehension, error risk, and scan speed:

### 1. Bare, unlabeled domain commands with no tooltips (Critical)
**Why it fails:** `Split Clip`, `Ripple Delete`, `Auto-Level`, `Normalize`, `Fade Curve`, and `Export Stems` are specialized audio-editing commands, not universal UI conventions. Removing both visible labels and hover tooltips turns the main toolbar into a memory test where a wrong guess—especially on destructive or global edits like `Ripple Delete` or `Normalize`—costs work.

**Fixes:**
- **Add visible text labels** next to all 6 toolbar actions. If horizontal space is tight, keep the highest-frequency actions labeled on the bar and move secondary commands (e.g., `Export Stems`, or `Auto-Level`/`Normalize` under a labeled `Levels` menu) into a labeled dropdown instead of stripping labels.
- **Add fast hover tooltips with keyboard shortcuts** (e.g., `Split Clip (S)`), and ensure generous button hit targets around the 20px icons.
- **Set clean accessibility attributes:** put `aria-hidden="true"` and `focusable="false"` on each `<svg>` paired with a visible label so screen readers don't double-announce. (Keep bare icons strictly for universal transport/utility controls elsewhere—like Play/Pause, Mute, Undo/Redo—with `aria-label` on the `<button>` and fast tooltips.)
- **Gate any future label removal** with a quick 5-person comprehension check (free-naming each icon at actual size, plus in-context toolbar matching); keep the visible label unless recognition is near-unanimous.

---

### 2. Four adjacent toolbar icons share the same square-box + waveform silhouette (Severe)
**Why it fails:** Users scan toolbars by outer contour first. Making `Split Clip`, `Auto-Level`, `Normalize`, and `Fade Curve` four identical squares with tiny interior waveform tweaks destroys fast group scanning and repeat recognition, forcing users to squint and causing frequent neighbor swaps.

**Fixes:**
- **Remove the enclosing square box** and give each of the 6 neighboring tools an unmistakably different outer silhouette built from 1–3 simple geometric primitives (test each as a solid black silhouette at 20–24px):
  - **Split Clip:** Open vertical cut/blade line slicing through a single horizontal clip bar (split open contour).
  - **Ripple Delete:** Two clip ends pulling inward across a deleted gap with opposing chevrons (collapsed-gap contour, clearly distinct from Split).
  - **Auto-Level:** Open horizontal slider or uneven vertical bars with a target marker (open asymmetric contour).
  - **Normalize:** Vertical bars rising cleanly to a flat top ceiling line (flat-topped peak contour).
  - **Fade Curve:** Open curved ramp/quarter-arc rising from bottom-left to top-right (diagonal/triangular contour).
  - **Export Stems:** Upward arrow leaving an open tray or stacked horizontal lines (open upward-arrow contour).

---

### 3. Detailed 24px SVGs CSS-shrunk to 12px track-list status badges (High)
**Why it fails:** Scaling a detailed `24×24` SVG down by 50% via CSS pushes strokes onto sub-pixels and collapses interior gaps into muddy grey smudges. A `12px` slot cannot carry multi-line illustrations.

**Fixes:**
- **At `12px` (anything below `14px`):** stop using detailed object icons entirely. Replace them with ultra-simple geometric indicators (a colored status dot, crisp checkmark, tiny arrow) or a short text pill (e.g., `Leveled`, `Normalized`, `Faded`).
- **If an icon is genuinely needed in the track list, bump the slot to `16px` and draw a dedicated simplified `16×16` variant** (`viewBox="0 0 16 16"`, `1px` safe padding / `14×14` live area): strip secondary interior lines, align strokes (`1.25px–1.5px`) to the pixel grid, and keep at least `1.5px` gaps between opposing strokes so paths never fuse.

---

### 4. Mixed icon families: 1px sharp outlines next to chunky solid fills (Moderate–High)
**Why it fails:** Mixing two packs breaks visual hierarchy and makes the interface feel assembled from spare parts. Chunky solid fills look permanently "active" or higher-priority than resting neighbors, while `1px` sharp outlines look thin and fragile against standard UI typography.

**Fixes:**
- **Commit to one icon family** across both the toolbar and sidebar (for a dense audio editor, a uniform outline family keeps the chrome calm; reserve solid fills only if you intentionally pair an outline/filled toggle for active states).
- **Lock one optical grid and stroke spec:**
  - Single `viewBox="0 0 24 24"` with `2px` safe padding (`20×20` live area) and optical keylines so shapes feel equal in weight (`18×18` square, `20×20` circle, `20×16` horizontal rect, `16×20` vertical rect, diagonal/triangle peaks to `20px`).
  - One stroke weight matched optically to adjacent UI text (`1.5px` or `2px` at `24×24` instead of `1px`), one `stroke-linecap` (`round` or `square`), one `stroke-linejoin` (`round` or `miter`), and one corner-radius scale.
- **Use `stroke="currentColor"` and `fill="none"`** (no hardcoded hex colors) so hover, active, disabled, and dark-mode states inherit cleanly from CSS.
