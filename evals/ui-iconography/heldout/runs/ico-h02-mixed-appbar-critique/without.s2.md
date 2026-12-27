Here is the critique of Copperleaf Studio’s icon setup, ranked from highest to lowest user impact, with concrete fixes for each.

---

### 1. Six bare, unlabeled 20px icons with no tooltips (Critical — Discoverability & Safety)
**Why it’s #1:** None of these six actions have universally understood icon metaphors (unlike Play, Pause, or Search). Worse, **Ripple Delete** is a destructive timeline edit that shifts downstream audio, and **Auto-Level** vs. **Normalize** are distinct audio processes that users cannot distinguish from bare icons. Without labels or tooltips, users are forced into trial-and-error ("mystery-meat navigation"), and keyboard/screen-reader users get no accessible names.

**Concrete fixes:**
- **Add visible labels** to the toolbar buttons (icon + short label), especially for high-risk or specialized actions: `Split`, `Ripple Delete`, `Auto-Level`, `Normalize`, `Fade`, `Export Stems`. If horizontal space is tight, keep visible labels on primary/destructive/output actions (`Split`, `Ripple Delete`, `Export Stems`) and group audio processing into a labeled `Audio ▾` menu or segmented group.
- **Add accessible hover and focus tooltips** (not native `title` attributes) with a ~250ms delay that display both the **action name and keyboard shortcut** (e.g., `Split Clip · S`, `Ripple Delete · ⇧⌫`).
- **Fix hit targets and grouping:** Keep the icon glyph at 16–20px, but wrap each in at least a **32×32px** (ideally 36×36px) button target with `aria-label` on any icon-only control. Separate logical groups with subtle vertical dividers: *Edit* (`Split`, `Ripple Delete`) | *Process* (`Auto-Level`, `Normalize`, `Fade`) | *Output* (`Export Stems`).

---

### 2. Four icons share the same "square box + tiny waveform" silhouette (Severe — Scannability & Recognition)
**Why it’s #2:** Users recognize toolbar icons by their **outer silhouette** in peripheral vision. Putting `Split Clip`, `Auto-Level`, `Normalize`, and `Fade Curve` inside identical square frames wastes ~40% of the 20×20px canvas on redundant borders and shrinks the only differentiating detail (the squiggles) to ~10px—making four adjacent tools look nearly identical.

**Concrete fixes:**
- **Drop the outer bounding boxes** and give each tool a distinct silhouette built from 2–4 simple geometric primitives:
  - **Split Clip:** Two separated clip blocks with a vertical cut line (or a razor/scissors—standard NLE/DAW convention).
  - **Auto-Level:** Three vertical fader/level bars aligned to a horizontal target line (or a level meter with a small sparkle/auto indicator).
  - **Normalize:** A single peak bar with an upward arrow hitting a horizontal ceiling line (representing peak/LUFS ceiling).
  - **Fade Curve:** A clean diagonal or bezier ramp wedge (no waveform squiggles).
  - *(For consistency)* **Ripple Delete:** A clip/trash shape paired with a leftward shift arrow (`←`); **Export Stems:** Stacked horizontal track bars with an outward arrow (`↗`).

---

### 3. Shrinking detailed 24px SVGs to 12px status badges via CSS (High — Optical Legibility)
**Why it’s #3:** Scaling a 24px SVG down by 50% halves its stroke weights (pushing 1–1.5px strokes onto subpixels) and collapses interior negative space. Anti-aliasing then blends the lines into grey smudges, so the track-list badges fail their only job: communicating applied effects at a glance.

**Concrete fixes:**
- **Stop CSS-scaling 24px icons to 12px.** Pick one of two patterns for the track list:
  1. **Compact text pills (recommended for audio states):** Use 18–20px-tall micro-badges with 1-word labels (`LVL`, `NORM`, `FADE`) and a hover tooltip showing exact parameters (e.g., `Normalized to -16 LUFS`). Text is far more legible than a 12px icon in a dense track list.
  2. **Dedicated optical-size icons:** If icons are required, bump the badge glyph to **14–16px** (or author a separate 12×12 `viewBox` set) with pixel-snapped paths, **1.25–1.5px strokes**, and at most 1–2 simplified shapes per icon.

---

### 4. Mixed icon families: 1px sharp outlines vs. chunky solid fills (Moderate–High — Visual Hierarchy & False State Cues)
**Why it’s #4:** Mixing two unrelated packs isn’t just an aesthetic issue—it **breaks state signaling**. Chunky solid-filled icons naturally read as "active / toggled on" or higher priority, while thin 1px outlines read as "inactive / disabled" (and render spidery/low-contrast on non-Retina displays).

**Concrete fixes:**
- **Standardize on a single icon family** (e.g., Lucide, Phosphor, or a custom set on one grid) with locked visual tokens:
  - **Grid:** 20×20px (2px live-area padding) for toolbars.
  - **Stroke weight:** **1.5px** at 20px (never 1px for primary controls).
  - **Corners & caps:** Pick one style everywhere (e.g., `stroke-linecap="round"`, `stroke-linejoin="round"`, 1.5px corner radius).
- **Reserve fill vs. outline strictly for state:** Use outline for default/inactive tools and filled (or tinted background + accent stroke) *only* when a mode or effect is actively toggled on.
