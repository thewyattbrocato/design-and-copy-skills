# Ledgerpine Product Illustration System Specification

**Purpose:** Enable multiple freelance illustrators to produce interchangeable, cohesive illustrations for **Ledgerpine** (a calm small-business bookkeeping web app) across **light and dark themes** using falsifiable construction rules rather than subjective mood adjectives.

---

## 1. Scale Tiers (Spot, Scene, Hero)

All illustrations are authored on a **`4 px` base grid** and exported as scalable SVGs (`viewBox` scaled proportionally; `vector-effect="non-scaling-stroke"` is **off**).

| Specification | Spot | Scene | Hero |
| :--- | :--- | :--- | :--- |
| **Artboard (`viewBox`)** | `96 × 96` | `320 × 220` | `640 × 360` (16:9) or `560 × 400` (split) |
| **Live safe area** | `80 × 80` (`8 px` margin) | `288 × 188` (`16 px` margin) | `592 × 312` (`24 px` margin) |
| **Rendered CSS size** | `48–80 px` (hard min `48 px`) | `200–320 px` wide | `400–640 px` wide |
| **UI placements** | Feature cards, inline callouts, tooltips, compact empty states | Zero-data tables, modal headers, reconciliation/confirmation states | Onboarding welcome, year-end closeout banners, full-page empty workspaces |
| **Composition** | Centered single focal object (or 1 primary + 1 badge/modifier); no ground plane | 1 focal subject + 2–3 supporting props on 1 horizontal baseline + optional backdrop shape | Asymmetric 60/40 balance: 1 primary focal group + 1 contextual cluster + desk/room baseline; `>= 30%` open negative space |
| **Human presence** | None | Cropped hands/forearms only (optional, max 1 pair) | Cropped hands or max 1–2 waist-up figures (only for human/collaboration moments) |
| **SVG file budget** | `<= 4 KB` | `<= 12 KB` | `<= 25 KB` |

---

## 2. Medium & Stroke / Line Grammar

### Medium
- **Pure geometric-organic vector SVG** authored in Figma or Adobe Illustrator.
- No raster embeds, no hand-drawn wobble filters, no pressure-sensitive variable-width brushes.

### Stroke Hierarchy (Two Weights Only)
1. **Primary structural stroke** (outer silhouettes, major object contours):
   - **Spot:** `2.0 px`
   - **Scene:** `2.0 px`
   - **Hero:** `2.25 px`
2. **Secondary interior stroke** (paper ruling, coin ridges, creases, foliage veins, desk seams):
   - **Spot / Scene:** `1.25 px`
   - **Hero:** `1.5 px`
3. **Unstroked shapes (0 px):** Cast shadows, backdrop shapes, and color-blocked accent highlights inside a stroked contour never carry strokes.

### Line Caps, Joins & Corners
- **Caps & joins:** Always `stroke-linecap="round"` and `stroke-linejoin="round"`.
- **Corner radius scale:**
  - Outer structural corners (ledgers, folders, monitors, cards): `4 px` (Spot), `6 px` (Scene), `8 px` (Hero).
  - Small hardware/detail corners (tabs, stamps, buttons): `2 px`.
  - Sharp `90°` corners are permitted **only** at internal seam intersections, never on outer object silhouettes.
- **Curve discipline:** Use clean circular arcs and minimal cubic Béziers with horizontal/vertical extrema handles. Avoid multi-node organic jitter.
- **Line breaks:** Decorative `4–6 px` gaps in secondary lines (e.g., a baseline or paper rule) are allowed sparingly (max 2 per Scene) to keep compositions airy; **never** break a primary outer silhouette.
- **Minimum stroke clearance:** Parallel stroked lines must keep at least `3 px` of open space between stroke edges on the artboard so they do not visually fuse at `1×` resolution.

---

## 3. Fill & Texture Rules

### Fill Construction
- **Flat color blocking only.** Every filled shape is a single solid semantic token.
- **Strictly aligned fills:** Fills sit cleanly inside strokes with zero offset. Faux print-misregistration / risograph offset fills are **banned** (they drift across illustrators and break crispness in dark mode).
- **Banned effects:** Linear/radial/mesh gradients, Gaussian blurs, SVG drop-shadow filters, and semi-transparent black/white overlays (`rgba(0,0,0,x)` / `rgba(255,255,255,x)`).

### Depth & Shading
- **Fixed light source:** Top-left (`135°`), consistent across every asset.
- **Form shading:** At most **one** flat cel-shade step per object (clipped cleanly inside the primary stroke), placed on the right or bottom face using the next darker step in the same token family (e.g., `--illus-brand-soft` shaded with `--illus-brand-primary`, or `--illus-surface` shaded with `--illus-surface-alt`).
- **Cast shadows:** Flat solid shapes using `--illus-shadow` (never black with opacity), resting directly on the horizontal baseline.

### Texture Rules
- **Banned:** Raster noise/grain PNGs, `feTurbulence` filters, chalk/watercolor brushes, and dense halftone screens.
- **Permitted vector micro-textures (Scene and Hero only; banned in Spot):**
  - **Ledger ruling:** 3–5 evenly spaced `1.25 px` horizontal lines using `--illus-ink-muted` to indicate text or bookkeeping rows.
  - **Subtle geometric hatch or dot-grid:** `45°` diagonal lines (`6 px` spacing, `1 px` stroke) or `2 px` dots (`8 px` grid) using `--illus-ink-muted` or `--illus-shadow`, confined to **at most 1 zone per Scene and 2 zones per Hero**.

---

## 4. Perspective Rule

Ledgerpine uses a **Strict Flat Orthographic Front-Elevation (`0° / 90°`)** system with **2.5D layering**.

- **Horizon & baseline:** All grounded objects sit on a single `0°` horizontal baseline.
- **Verticals:** All upright edges are strictly `90°` vertical. No converging verticals.
- **Depth cues:** Communicated solely through **painter's-order overlap**, **flat cast shadows**, and **straight-on thickness extrusions** (e.g., the front edge of a coin stack, ledger spine, or folder tab drawn parallel to the picture plane).
- **Allowed tilt angles:** Floating or casually placed flat items (receipts, invoices, sticky notes, pine sprigs) may tilt only at discrete increments of **`±6°` or `±12°`** to maintain a calm, deliberate rhythm.
- **Explicitly banned:**
  - Isometric (`30°`) or dimetric grids.
  - 1-, 2-, or 3-point vanishing-point perspective.
  - Foreshortened limbs or wide-angle distortion.
  - Top-down / flat-lay desk views (never mix bird's-eye views with front-elevation objects).

---

## 5. Role-Based Palette & Light/Dark Ground Compatibility

Every SVG ships as a **single theme-adaptive file**. Illustrators must bind every `fill` and `stroke` to a **semantic CSS custom property** (never raw hex values without a token binding).

### Semantic Color Roles

| Token | Role | Light Mode (Ground `#F6F8F6`) | Dark Mode (Ground `#161C19`) |
| :--- | :--- | :--- | :--- |
| `--illus-ink` | Primary strokes, key dark anchors | `#1E2B26` | `#DCE5E0` |
| `--illus-ink-muted` | Secondary strokes, ledger lines, hatches | `#6B7D75` | `#7F9289` |
| `--illus-surface` | Paper, receipts, cards, primary object bodies | `#FFFFFF` | `#252F2A` |
| `--illus-surface-alt` | Folders, envelopes, desk planes, backdrop shapes | `#E9F0EC` | `#1C2420` |
| `--illus-shadow` | Flat cast shadows, recessed creases | `#D4DFD9` | `#101513` |
| `--illus-brand-primary` | Signature pine accent (checkmarks, tabs, botanicals) | `#2F6F55` | `#4E9F7D` |
| `--illus-brand-soft` | Tinted brand fill (ledger covers, soft highlights) | `#CCE3D7` | `#264538` |
| `--illus-accent-warm` | Ochre/brass (coins, clips, stamps) — focal accent | `#D49A45` | `#E0A958` |
| `--illus-accent-alert` | Terracotta — overdue/error states **only** | `#C8624B` | `#DF7B65` |

### Light/Dark Compatibility Rules
1. **Single-SVG architecture:** Do not maintain separate `-light.svg` and `-dark.svg` files. Export paths with `fill="var(--illus-surface, #FFFFFF)"` and `stroke="var(--illus-ink, #1E2B26)"` so standalone previewing works while production apps override tokens via CSS.
2. **No sticker halos:** Never wrap illustrations in a white outline to make them visible on dark mode; `--illus-surface` and `--illus-surface-alt` shift into elevated dark-slate tones so paper reads as crisp without glaring.
3. **No alpha-black or alpha-white:** All shadow and tint roles are opaque tokens.
4. **Contrast floors (verified in both themes):**
   - `--illus-ink` vs. `--illus-surface` and app ground: `>= 7:1`.
   - `--illus-brand-primary` and `--illus-accent-warm` vs. `--illus-surface` and app ground: `>= 3:1` (WCAG 1.4.11 non-text contrast).
5. **Color area budget (per illustration):**
   - Neutrals (`ink`, `surface`, `surface-alt`, `shadow`): **70–80%**
   - Brand pine (`brand-primary`, `brand-soft`): **15–20%**
   - Warm brass (`accent-warm`): **<= 15%** (max 1–2 small focal points)
   - Alert terracotta (`accent-alert`): **0%** in normal states; **<= 10%** in error/overdue states.

---

## 6. Figure & Character Stance

Full-body characters are the fastest source of style drift across freelance contributors. Ledgerpine is **object- and workspace-first**.

- **Tiered presence:**
  - **Spot:** **0 humans, 0 hands.** Bookkeeping artifacts and restrained pine/botanical accents only.
  - **Scene:** **Objects-first.** Human presence is limited to **cropped hands/forearms** entering from an artboard edge or behind an object (e.g., stamping an invoice, placing a receipt, holding a pen). Max 1 hand or 1 pair per Scene.
  - **Hero:** Optional **waist-up editorial figures** (max 1–2 people) reserved strictly for human-centered workflows (onboarding, inviting an accountant, support).
- **Proportions:** Naturalistic-editorial. **No Corporate Memphis / rubber-hose anatomy** (no noodle limbs, no oversized hands, no tiny heads). Keep realistic head-to-shoulder ratios (~1:2.5) and clean cuffed sleeves.
- **Skin tones:** Use a fixed **4-step naturalistic skin palette** (`#F1D2BC`, `#D6A583`, `#9C6A49`, `#5E3C27`). Never use brand green, blue, or purple skin. Skin tokens **do not invert** in dark mode—they remain constant and rely on `--illus-ink` contours for edge definition.
- **Facial features (Hero only):** Minimal and calm—small dot or gentle arc eyes, simple or omitted nose bridge, relaxed closed smile. No exaggerated open-mouth grins, raised-eyebrow shock, or cartoon action lines.
- **Clothing & posture:** Solid fills using `--illus-surface-alt` or `--illus-brand-soft` with at most 2 interior seam lines (no plaids, stripes, or logos). Calm seated or desk-side postures only—no jumping, fist-pumping, or confetti celebrations.

---

## 7. Detail Density Ceiling for Small Spot Sizes

Spots (`96 × 96` artboard, rendered down to `48 × 48 px`) are governed by hard numeric ceilings to prevent muddying:

| Constraint | Hard Ceiling (at `96 × 96` artboard) | Rendered Equivalent (at `48 × 48 px`) |
| :--- | :--- | :--- |
| **Distinct objects** | `<= 2` (1 primary subject + at most 1 small badge/modifier) | 1 clear silhouette + 1 quick read |
| **Total vector paths** | `<= 12` (fills + strokes combined) | Clean, lightweight DOM |
| **Secondary (`1.25 px`) interior lines** | `<= 4` (e.g., 3 short bars to suggest receipt text) | Crisp internal rhythm |
| **Minimum feature / gap size** | `>= 4 px` | `>= 2 px` (above sub-pixel blur) |
| **Minimum parallel stroke clearance** | `>= 3 px` edge-to-edge | `>= 1.5 px` (prevents stroke welding) |
| **Color roles** | `<= 3` fill tokens + `--illus-ink` | High figure-ground clarity |

- **Explicitly banned in Spot:** Human hands or figures, background shapes/blobs, floor cast shadows, readable text or numerals (use abstract `1.25 px` bars), hatches/dot patterns, and 3+ overlapping object layers.
- **The 48 px Pass/Fail Gate:** Every Spot must be inspected at **`48 × 48 px` at `100%` zoom** on both `#F6F8F6` (Light) and `#161C19` (Dark). If the silhouette does not read within 1 second or any two strokes visually merge, simplify before approval.

---

## 8. Freelancer Handoff & QA Gate

Before any asset merges into the Ledgerpine icon/illustration library, it must pass this binary checklist:

1. **Template compliance:** Built inside the official Figma artboard (`96×96`, `320×220`, or `640×360`) on the `4 px` grid with required safe margins.
2. **Stroke audit:** Only `2.0 / 1.25 px` (Spot/Scene) or `2.25 / 1.5 px` (Hero), all `round` caps and joins, zero strokes on shadows/backdrops.
3. **Perspective audit:** `0°` baseline, `90°` verticals, tilted paper strictly `±6°` or `±12°`, zero vanishing points or isometric angles.
4. **Token & theme audit:** Zero hardcoded unmapped hexes, zero gradients/blurs/alpha-blacks; verified visually in both Light (`#F6F8F6`) and Dark (`#161C19`) preview frames.
5. **Density & hygiene audit:** Spot assets meet all Section 7 ceilings and pass the `48 px` legibility test; SVGs are SVGO-cleaned with no inline `<style>` tag collisions and stay under the tier KB budget.
