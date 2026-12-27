*Assumption: Ledgerpine is a web-first small-business bookkeeping app rendered in sRGB across a light warm-neutral UI ground and a dark slate/pine UI ground, shipping illustrations primarily as theme-aware SVGs.*

# Ledgerpine Product Illustration System Specification

## 1. Justification Gate (Where Art Belongs vs. Where It Stops)

Before commissioning or placing an illustration, the surface must pass this gate:

- **Illustrate:** Low-density empty states (first-run invoice list, unlinked bank feed), onboarding steps, calm confirmation moments (books closed for the month), and landing/marketing sections that clarify an abstract bookkeeping concept.
- **Skip illustration (use typography, whitespace, or real UI):** High-anxiety or error states (failed bank sync, overdue tax alerts, payment denials, reconciliation mismatches), dense data tables, compact multi-column pricing/comparison grids, and narrow toolbars. Never put cheerful artwork on financial friction.

---

## 2. Scale Tiers & Detail Density Ceiling

Size dictates simplification. Never scale a Scene down into a Spot container, and never strand a 24px UI icon inside an empty-state canvas.

| Tier | Rendered Size | Standard Artboard (`viewBox`) | Element Budget | Grounding & Framing | Approved Surfaces |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Spot** | `64–112px` (square) | `96 × 96` (`1:1`) | **1–2** simple objects | Zero background scenery; floating silhouette with `8px` internal safe margin | Feature cards, inline callouts, section markers, compact list headers |
| **Scene** | `160–320px` (4:3 or 16:10) | `320 × 240` (`4:3`) | **1** focal subject + **1–2** supporting props | Light environmental grounding (single baseline rule, desk edge, or soft paper cutout); minimum 30% open canvas | Empty states, onboarding cards, modal headers, completion states |
| **Hero** | Full-width banner / opener (`480–1200px+`) | `960 × 540` (`16:9`) | **1** dominant focal cluster + **2–3** secondary depth planes | Planned foreground/midground depth; reserved quiet zone (≥35% low-contrast area) for overlaid headlines or CTAs | Marketing heroes, launch announcements, long-form editorial openers |

*Grid consistency rule:* When a layout displays 4–6 narrow cards side by side (~240px wide), lock every card to the **Spot** tier (or use functional UI icons / cropped UI snippets) so no single card pulls disproportionate visual weight.

### Detail Density Ceiling for Small Spot Sizes (`64–112px`)

To prevent strokes from collapsing into noise at `64px`, every Spot illustration must pass all five hard limits:

1. **Object cap:** Maximum **2 distinct physical objects** (e.g., a folded receipt tucked into a brass clip—never a full desk setup).
2. **Interior line cap:** Maximum **4–6 interior detail lines** across the entire artboard. No cross-hatching, fine ruling lines, or micro-ornamentation.
3. **Minimum gap floor:** Maintain at least **`4px` of open negative space** (at the `96 × 96` artboard scale) between parallel strokes or adjacent shapes so fills do not optically fuse at `64px`.
4. **Zero embedded text or numbers:** Never draw readable words, dollar figures, or tiny chart labels inside a Spot. Represent ledger lines with at most 2–3 abstract horizontal dashes.
5. **Thumbnail silhouette test:** Shrink the exported Spot to **`48 × 48px` in monochrome**. If the primary object is not immediately recognizable within one second, cut detail before final delivery.

---

## 3. Medium & Stroke / Line Grammar

All illustrators work in **clean, geometric-editorial vector (SVG)** so assets scale crisply across Retina displays and swap tokens cleanly between light and dark themes. Never mix raster painterly brushes, 3D clay renders, or hand-jittered sketchy lines into the product set.

- **Stroke weight (locked by tier):**
  - **Spot (`96 × 96`):** `2px` uniform primary stroke; optional `1.5px` for secondary interior folds. **Hard floor:** no stroke may render thinner than `1.25px` at its smallest display size (`64px`).
  - **Scene (`320 × 240`):** `2px` primary contour; `1.5px` interior details and baseline rules.
  - **Hero (`960 × 540`):** `2.5px` foreground contours; `1.5px` midground/background elements to reinforce depth.
- **Line modulation:** Monoline only (constant stroke width). No calligraphic pressure tapers or rough brush edges.
- **Caps, joins, and corners:** `stroke-linecap: round`, `stroke-linejoin: round`. External geometric corners (ledgers, receipts, envelopes) use a consistent subtle corner radius (`2–4px` on `96 × 96`; `4–6px` on `320 × 240`)—never razor-sharp 0px corners or bloated pill-blobby shapes.
- **Line closure:** Outer silhouettes are always closed paths so fills sit cleanly inside strokes without leaking. Interior accent lines (e.g., a paper crease or stamp edge) may remain open.

---

## 4. Fill & Texture Rules

- **Fill model:** Flat solid fills paired with **one hard-edged shadow plane** per object. No multi-stop soft gradients, radial glows, glossy specular highlights, or Gaussian drop shadows.
- **Light direction:** Locked consistently from **top-left (45°)** across every asset. Cast and form shadows always fall to the **bottom-right**.
- **Texture discipline:**
  - **Spot:** **Zero texture.** Flat fills and strokes only, keeping small surfaces crisp and lightweight.
  - **Scene & Hero:** Optional restrained **monochrome paper grain or fine stipple halftone** (max 8–12% opacity, clipped strictly inside fill shapes—never bleeding past outer contours). No grunge, watercolor washes, or photographic overlays.
- **Overlap & layering:** Objects overlap cleanly using solid opaque fills (no muddy semi-transparent overlays where two colored shapes cross).

---

## 5. Perspective Rule

- **Locked projection: Flat orthographic (0° front-elevation).**
- Every ledger, envelope, receipt, folder, calendar, and botanical element is drawn straight-on with zero vanishing point and no foreshortening.
- **Depth cues:** Achieve depth strictly through **layering (foreground overlapping midground)**, **hard-edged 45° shadow planes**, and **subtle scale contrast**—never by tilting objects into isometric (`30°`) or 2-point perspective.
- **Why this is non-negotiable:** Mixing orthographic flat objects with isometric blocks is the fastest way a multi-freelancer library drifts into visual chaos. Orthographic geometry mirrors the calm, structured grid of a bookkeeping ledger.

---

## 6. Role-Based Palette & Light / Dark Ground Compatibility

Illustrators never hardcode arbitrary hex colors. Every path is assigned one of **six semantic roles** mapped to CSS custom properties so a single SVG renders natively in both themes.

| Role Token | Function | Light Theme Value | Dark Theme Value | Usage Limit |
| :--- | :--- | :--- | :--- | :--- |
| `--ill-ink` | Primary strokes, key silhouettes | Deep Pine Charcoal (`#1B2A24`) | Warm Off-White (`#E6ECE8`) | Structural backbone of every asset |
| `--ill-ink-muted` | Secondary interior lines, baselines | Muted Slate (`#5B6D65`) | Cool Sage-Gray (`#8FA39A`) | Supporting structure only |
| `--ill-surface` | Primary object fill (paper, folders, envelopes) | Warm Paper (`#F7F5F0`) | Elevated Slate (`#24302B`) | Dominant fill area (50–70% of filled space) |
| `--ill-shadow` | Hard-edged 45° shadow planes, depth layers | Stone Tint (`#E3DFD5`) | Deep Pine-Slate (`#16201C`) | Grounding and plane separation |
| `--ill-accent-primary` | Brand focus (pine, active marker, stamp) | Ledgerpine Green (`#2D6A4F`) | Luminous Pine (`#52B788`) | **Max 15–20%** of filled area; draws the eye first |
| `--ill-accent-warm` | Tactile contrast (brass clip, manila tab, wax seal) | Muted Ochre (`#C98A3A`) | Soft Amber (`#E0A85C`) | **Max 10%** of filled area; secondary warmth only |

*Semantic color boundary:* Do not use UI alert red or bright neon green inside product illustrations; keep visual feedback distinct from system status indicators.

### Light & Dark Ground Compatibility Rules

1. **Transparent canvas only:** Every SVG ships with a transparent background so artwork rests directly on the UI surface. **Never** place artwork inside a white rectangular sticker box or opaque card cutout on dark mode.
2. **Tokenized SVG swap (primary method):** All fills and strokes reference the semantic role tokens above (via CSS classes or `var(--ill-*)`). On dark UI surfaces (e.g., `#111815`), `--ill-ink` flips to light warm-gray and `--ill-surface` shifts to an elevated dark slate so dark linework never vanishes and bright white fills never glare.
3. **Contrast verification:** Every primary contour (`--ill-ink`) must maintain at least **4.5:1 contrast** against the UI ground in both themes; `--ill-surface` must step visibly off the page background (either via value contrast or its `--ill-ink` outer stroke).
4. **Raster fallback hygiene:** If a Hero asset ever requires a PNG/WebP export (e.g., email or social), export separate light-ground and dark-ground files with clean alpha transparency—never matte against white, which leaves jagged light haloes on dark surfaces.

---

## 7. Figure & Character Stance

- **Object-led by default.** Ledgerpine is a calm financial tool; trust comes from tangible, architectural clarity rather than cartoon mascots. Build metaphors from **bookkeeping and tactile studio objects**: cloth-bound ledgers, stamped receipts, brass binder clips, index tabs, envelopes, mechanical counters, desk lamps, and restrained botanical pine motifs.
- **Explicitly banned tropes:** Rubber-limbed flat SaaS characters (elongated pastel arms, tiny heads, oversized shoes), floating UI cards, lightbulbs for ideas, rockets for growth, giant interlocking gears, handshakes, and generic smiling pigs/coins.
- **Exception rule (human presence):** Only introduce human elements in rare **Hero** or onboarding moments where collaboration (e.g., owner + bookkeeper) is the explicit subject. When used:
  - Prefer **cropped hands at a desk** interacting with a physical object (passing a folder, stamping a ledger) over full-body characters.
  - If full figures appear, use **natural adult proportions**, grounded everyday clothing, and understated, calm expressions—never faceless blobs or exaggerated cartoon poses.

---

## 8. Quiet Zones, Crop Survival & Delivery Specs

- **Quiet zones:**
  - **Spot:** `8px` clear margin on all four sides of the `96 × 96` artboard.
  - **Scene:** `16px` clear margin on all four sides; keep the visual focal center within the middle 60% of the canvas.
  - **Hero:** Reserve a designated low-density quiet zone (at least 35% of the frame, typically left or top depending on layout) free of `--ill-ink` linework or `--ill-accent-primary` focal elements so headlines and buttons read cleanly.
- **Crop survival (Hero):** Compose the primary focal cluster within the central **`4:3` safe zone** of the `16:9` artboard so the illustration survives square (`1:1`), `4:3`, and `16:9` crops without severing the main subject.
- **SVG export hygiene:**
  - Clean, semantic layer/class names matching the six palette tokens (`ill-ink`, `ill-surface`, etc.)—no inline hardcoded hex values in final product SVGs.
  - No embedded raster bitmaps, unused `<defs>`, hidden layers, or `<text>` elements.
  - Submit every asset paired with a **side-by-side light-ground and dark-ground preview sheet** at 1× rendered size (`64px` / `96px` for Spots) before final sign-off.

---

## 9. Quick Calibration Checklist (Do / Avoid)

| Dimension | Do | Avoid |
| :--- | :--- | :--- |
| **Metaphor** | Pair two concrete desk/bookkeeping objects to show a shift (e.g., loose receipts aligning into a clipped folder) | Rockets, lightbulbs, handshakes, puzzle pieces, floating app windows |
| **Spot density** | 1–2 objects, ≤6 interior lines, reads cleanly as a `48px` silhouette | Miniature multi-object scenes with tiny numbers or dense hatching |
| **Perspective** | Straight-on flat orthographic with 45° shadow planes | Isometric cubes mixed with flat envelopes |
| **Dark mode** | Transparent canvas with swapped semantic ink/surface tokens | Dark lines disappearing on dark slate, or white sticker boxes |
| **Placement** | Calm empty states, onboarding, landing heroes | Billing failure banners, tax error alerts, dense ledger tables |
