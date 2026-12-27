*Assumptions: desktop browser UI for podcasters/audio editors, standardizing on a `24×24` primary icon grid (rendered at `20px` in the toolbar) with `16×16` compact variants and `12px` track-list indicators.*

### 1. Six bare, unlabeled, tooltip-less domain commands in the main toolbar (Worst)
**Why it fails:** Every one of these six actions (*Split Clip*, *Ripple Delete*, *Auto-Level*, *Normalize*, *Fade Curve*, *Export Stems*) is a specialized audio-editing command, not a universal convention. Stripping both visible labels and hover tooltips turns the toolbar into a guessing game—especially dangerous because **Ripple Delete** is destructive and shifts downstream clips out of sync.

**Concrete fixes:**
- **Add visible text labels** beside each icon (e.g., `Split`, `Ripple Delete`, `Auto-Level`, `Normalize`, `Fade`, `Export Stems`) and mark the accompanying `<svg>` with `aria-hidden="true"` and `focusable="false"` so screen readers do not double-announce.
- **Add fast hover tooltips with keyboard shortcuts** (e.g., `Split Clip (S)`) and ensure comfortable button hit targets (`32px–40px`) around the `20px` icon.
- **If horizontal space is tight,** keep high-frequency editing actions labeled on the bar and move lower-frequency commands (such as *Normalize*, *Auto-Level*, or *Export Stems*) into a labeled dropdown or overflow menu instead of dropping labels.
- **Reserve bare icons strictly for universal controls** (Play/Pause, Skip, Mute, Undo/Redo, Search, Settings), always paired with `aria-label` and tooltips.
- **Validate before ever removing a label:** run a quick 5-person free-naming test (isolated icons at actual size) and in-context matching test against the task names; keep the label unless recognition is near-unanimous.

---

### 2. Four adjacent icons share identical square-box + tiny-waveform silhouettes
**Why it fails:** Even with labels, users scan toolbars by outer contour. Giving *Split Clip*, *Auto-Level*, *Normalize*, and *Fade Curve* the same boxed outer silhouette with tiny internal squiggles destroys fast group scanning and repeat recognition—forcing users to stop and read every label on every edit.

**Concrete fixes:**
- **Remove the enclosing square box** and give each neighboring control a distinct outer silhouette built from 1–3 simple geometric primitives:
  - **Split Clip:** vertical cut line / split-gap silhouette (tall vertical axis with a clear center break, no outer box).
  - **Ripple Delete:** notched/directional silhouette combining a cut or trash form with a leftward pull-back arrow closing a gap.
  - **Auto-Level:** open horizontal slider/fader bars or balanced level lines (wide horizontal rhythm).
  - **Normalize:** vertical peak bars rising to a clean flat ceiling bar (distinct top-capped silhouette).
  - **Fade Curve:** clean open exponential/diagonal arc curve (open triangular/curved silhouette, no frame).
  - **Export Stems:** outward/upward arrow leaving stacked horizontal track lines (open directional silhouette).
- **Run a solid-silhouette check at `20px`/`24px`:** fill every icon solid black and view all six side by side—if any two outer contours look interchangeable, redraw one.

---

### 3. Detailed 24px SVGs CSS-shrunk to 12px status badges in the track list
**Why it fails:** Scaling a detailed `24×24` SVG down to `12px` via CSS halves stroke widths onto sub-pixel boundaries and collapses interior gaps into grey smudges, making the status badges unreadable noise.

**Concrete fixes:**
- **At `12px` (below `14px`), drop detailed icons entirely:** replace them with ultra-simple geometric indicators (status dot, tiny check, lock) or compact text pills (e.g., `Leveled`, `Norm`, `Faded`).
- **If a track-list icon is truly needed, step the slot up to `16px`** and draw a dedicated simplified `viewBox="0 0 16 16"` variant:
  - `1px` live padding (`14×14` live area).
  - Pixel-aligned `1.25px–1.5px` strokes (never scaled-down hairlines).
  - Strip secondary interior lines and keep minimum gaps `>=1.5px` so opposing strokes never fuse.

---

### 4. Mixed icon families (1px sharp outlines beside chunky solid fills)
**Why it fails:** Combining thin `1px` sharp-corner outlines with heavy solid icons from a second pack breaks visual cohesion and distorts hierarchy—solid icons visually read as "active" or "primary" even when unselected, and `1px` strokes lose contrast against dark studio toolbars.

**Concrete fixes:**
- **Standardize on one icon family** across both the toolbar and sidebar (using filled variants only if you intentionally reserve fill for active/selected state across the entire system).
- **Lock one optical grid and stroke grammar:**
  - `viewBox="0 0 24 24"` with `2px` safe padding (`20×20` live area).
  - Balance visual mass with optical keylines: `18×18` square, `20×20` circle, `20×16` horizontal rectangle, `16×20` vertical rectangle, and peaks reaching `20px` for triangles/diagonals.
  - Lock one stroke weight (`1.5px` or `2px` at `24×24`, matched optically to adjacent UI text weight), one `stroke-linecap` and `stroke-linejoin` (e.g., `round`/`round`), and one corner-radius scale.
- **Use `currentColor` everywhere:** set `stroke="currentColor" fill="none"` (or `fill="currentColor"` for a solid family) with zero hardcoded hex values so hover, active, disabled, and dark-mode states inherit cleanly from CSS.
