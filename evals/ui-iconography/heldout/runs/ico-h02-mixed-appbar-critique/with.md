*Assumptions: Desktop browser workspace for podcasters/audio editors; standardizing primary toolbar/sidebar icons on a `24×24` grid and compact UI icons on `16×16`.*

### Problems Ranked Worst-First (with Concrete Fixes)

#### 1. Six bare, unlabeled domain-specific toolbar icons with no tooltips
**Why it’s worst:** *Split Clip, Ripple Delete, Auto-Level, Normalize, Fade Curve,* and *Export Stems* are specialized audio-editing commands—not universal conventions—and *Ripple Delete* is destructive to timeline sync. Shipping them as bare 20px icons with no labels and no tooltips turns the primary toolbar into a guessing game that fails first-time decoding, repeat recognition, and screen-reader accessibility.

**Concrete fixes:**
- **Add visible text labels** beside all six commands (e.g., `Split`, `Ripple Delete`, `Auto-Level`, `Normalize`, `Fade`, `Export Stems`), and put `aria-hidden="true" focusable="false"` on each `<svg>` so screen readers don’t double-announce.
- **If horizontal space is tight**, keep the highest-frequency actions labeled on the bar and move secondary/batch commands (such as *Auto-Level*, *Normalize*, or *Export Stems*) into a labeled dropdown (e.g., `Audio ▾` or `Export ▾`) rather than stripping labels.
- **Add immediate hover/focus tooltips** showing the full command name and keyboard shortcut (e.g., `Split Clip (S)`), with comfortable button hit targets (at least `32–36px` tall).
- **Reserve bare icon-only buttons** strictly for universal transport/utility controls (*Play/Pause, Skip, Mute, Undo/Redo, Search, Settings*), paired with `aria-label` and tooltips.
- Before ever removing a label from a custom editing icon in the future, run a **5-person comprehension check** (free-naming in isolation + matching in toolbar context) and keep the label unless recognition is near-unanimous.

---

#### 2. Four adjacent toolbar icons share the same outer silhouette (waveform inside a square box)
**Why it’s #2:** Putting *Split Clip, Auto-Level, Normalize,* and *Fade Curve* inside identical square frames with tiny squiggly lines kills fast peripheral scanning. Even repeat users will hesitate or misclick between neighbors because the outer contours are indistinguishable at 20–24px.

**Concrete fixes:**
- **Remove the shared square box** and give each of the six neighboring controls a distinct outer silhouette using 1–3 simple geometric primitives (verify each reads clearly as a solid silhouette at `24px`):
  - **Split Clip:** Two separated horizontal clip bars divided by an open vertical cut/playhead line (or an open scissors/blade profile).
  - **Ripple Delete:** A cut/trash silhouette paired with a leftward collapse arrow to signal closing the gap.
  - **Auto-Level:** Open horizontal slider/equalizer bars aligning to a center reference line (no outer frame).
  - **Normalize:** An open peak/bar rising to touch a crisp horizontal ceiling cap line.
  - **Fade Curve:** A clean open diagonal/exponential ramp arc with no enclosing box.
  - **Export Stems:** Stacked horizontal track layers with an outward-pointing arrow breaking out of the top-right.

---

#### 3. Detailed 24px SVGs CSS-shrunk to 12px track-list status badges
**Why it’s #3:** Scaling a detailed `24×24` SVG to `12px` via CSS halves stroke widths onto sub-pixel boundaries and collapses interior gaps so strokes fuse into grey smudges. At `12px`, detailed object metaphors cannot render legibly regardless of CSS tweaks.

**Concrete fixes:**
- **Keep `12px` status indicators ultra-simple:** Replace the shrunk SVGs in the episode track list with simple geometric indicators (status dot, checkmark, tiny slash) or compact text pills (`Norm`, `Fade`, `Auto`).
- **If you want recognizable icon badges, step up to `16px` and draw dedicated `16×16` variants** (`viewBox="0 0 16 16"`, `1px` safe padding / `14×14` live area):
  - Use pixel-aligned `1.25px`–`1.5px` strokes instead of scaled-down hairlines.
  - Strip secondary interior detail and enforce `>= 1.5px` minimum gaps between opposing strokes so paths never fuse.

---

#### 4. Mixed icon families (1px sharp-corner outlines beside chunky solid fills)
**Why it’s #4:** Mixing two unrelated packs breaks visual hierarchy—the heavy solid icons visually dominate the 1px outlines, creating false "active" or "primary" emphasis on arbitrary tools and making the sidebar and toolbar look stitched together.

**Concrete fixes:**
- **Consolidate onto one icon family** across both toolbar and sidebar with a single locked specification:
  - **Grid & optical keylines:** Standardize on `viewBox="0 0 24 24"` with `2px` safe padding (`20×20` live area). Balance perceived mass using optical keylines (`18×18` for squares, `20×20` for circles, `20×16` / `16×20` for rectangles, peaks to `20px` for triangles/diagonals).
  - **Stroke grammar:** Lock one stroke weight (`1.5px` or `2px` at `24×24`, matched optically to adjacent UI text weight—retire the 1px hairlines), one `stroke-linecap` and `stroke-linejoin` (e.g., both `round`), and one corner-radius scale. If solid fills are used at all, reserve them strictly as the **selected/active state** of the same family.
  - **Color inheritance:** Use `stroke="currentColor" fill="none"` (or `fill="currentColor"` for filled states) with zero hardcoded hex colors so hover, active, disabled, and dark-mode styles work automatically.
