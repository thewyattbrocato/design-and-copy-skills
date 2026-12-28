# Ledgerpine Product Illustration System Specification (v1.0)

This specification defines a deterministic, multi-illustrator visual system for **Ledgerpine**. Every rule below is measurable and auditable so assets created by different freelancers over the next 12 months read as a single coherent library across both light and dark themes.

---

## 1. Scale Tiers

All illustrations are authored in one of three fixed tiers. Do not scale a `scene` down to fill a `spot` slot, or scale a `spot` up into a `hero`.

| Attribute | **Spot** | **Scene** | **Hero** |
| :--- | :--- | :--- | :--- |
| **Artboard (`viewBox`)** | `64 × 64` | `200 × 160` | `400 × 240` |
| **Rendered CSS size** | `40–64 px` square | `160–240 px` wide | `320–480 px` wide |
| **Safe margin (all sides)** | `4 px` | `12 px` | `20 px` |
| **Focal subjects** | `1` primary object (+ optional `1` small modifier, e.g., checkmark, coin, pine sprig) | `2–3` related objects in one tight cluster | `1` focal vignette (`3–5` objects) + subtle environmental framing |
| **Ground wash / backdrop** | Prohibited | Optional (1 soft organic or pill shape behind cluster) | Required (1–2 low-contrast framing shapes) |
| **Human presence** | Prohibited | Optional (1 cropped hand/forearm) | Optional (1–2 cropped hands/forearms) |
| **Primary UI placements** | Table empty rows, list badges, inline callouts, compact cards, onboarding checklist items | Full-page empty states, modal confirmations, error/404 states, feature education cards | Welcome banners, upgrade/billing headers, year-end closeout flows, marketing-to-app entry |

---

## 2. Medium & Stroke / Line Grammar

**Medium:** Pure vector SVG only. No raster textures, no brush-stroke filters, no hand-drawn roughen/wobble effects, and no bitmap exports as source deliverables.

### Optical Stroke System
Strokes are normalized so every tier maintains a consistent **~1.5 px optical weight** at its nominal rendered size. All paths must use uniform stroke width (no variable-width calligraphic profiles).

| Artboard Tier | Primary Contour (outer silhouettes & major edges) | Secondary Detail (interior seams, ledger rules, folds) |
| :--- | :--- | :--- |
| **Spot (`64 × 64`)** | `1.75 px` | `1.25 px` (use sparingly; see Section 7) |
| **Scene (`200 × 160`)** | `2.0 px` | `1.5 px` |
| **Hero (`400 × 240`)** | `2.0 px` | `1.5 px` |

### Line Mechanics
- **Caps & Joins:** `stroke-linecap="round"` and `stroke-linejoin="round"` globally. Never use sharp miter spikes.
- **Closed Silhouettes:** Every foreground object must have a closed primary contour path. Open paths are allowed only for interior detail lines (paper folds, ledger lines, receipt perforations, pine needles) and the optional baseline.
- **Corner Radii:**
  - Man-made paper/hardware (ledgers, receipts, cards, folders, calculators): `2 px` radius on `spot`, `3–4 px` on `scene`/`hero`.
  - Soft/botanical forms (leaves, clouds, ambient washes): smooth cubic Béziers with no kinks or sharp inflection points.
- **Overlapping Strokes:** Do not use double-stroked outlines or offset "misregistered print" strokes. Fill paths sit cleanly inside their matching contour paths (stroke centered or aligned outside; no intentional fill-bleed offset).

---

## 3. Fill, Shading & Texture Rules

### Fills
- **Flat vector fills only.** Linear, radial, and mesh gradients are prohibited on all foreground objects.
- **No Gaussian blurs or SVG `<filter>` drop shadows.** Depth is communicated through flat value steps and layering.

### Lighting & Shading
- **Fixed light direction:** Top-left (`315°` / 10:30 o'clock).
- **Hard-edged cel-shading (1 step max):** Shadows on objects are flat vector shapes using the designated shadow/secondary token (no semi-transparent black overlays, which turn muddy on dark grounds).
- **Cast shadows:**
  - `Spot`: Prohibited.
  - `Scene` & `Hero`: Flat horizontal ground-contact ellipse or offset silhouette directly beneath resting objects, using `ground-wash` or `surface-muted` at 100% opacity (never blurred).

### Texture
- **Standardized vector hatch only:** No noise, grain, stipple brushes, or custom patterns.
- A single approved **45° diagonal line-hatch SVG `<pattern>`** (`1 px` stroke, `5 px` pitch, using `ink-subtle`) is provided in the starter kit.
- **Usage cap:** Prohibited on `spot`. On `scene` and `hero`, hatch fills may cover **≤ 15% of total filled area** and only on secondary surfaces (e.g., folder interior, desk pad, background envelope)—never on the primary focal object.

---

## 4. Perspective & Spatial Rule

**Projection:** Flat **2D frontal orthographic elevation** with **2.5D layered depth**.

- **Zero vanishing points:** No 1-point, 2-point, or 3-point perspective. No isometric (`30°`) projections—isometric grids introduce angle drift across freelancers and clutter small `spot` slots.
- **2.5D depth via stacking:** Show thickness and layering through Z-order overlap (e.g., a receipt tucked behind an invoice, a folder tab behind a ledger, a coin overlapping a card) and simple vertical/horizontal extrusion edges (e.g., a book spine or stack of bills shown as `3–4 px` parallel edge lines).
- **Allowed tilt:** Loose paper artifacts (receipts, tags, stamps, floating leaves) may rotate up to **`±12°`** to break rigidity. Primary containers (ledgers, folders, monitors, calculators) stay strictly axis-aligned (`0°`).
- **Baseline:** In `scene` and `hero`, grounded objects rest on a single horizontal baseline (either implied by alignment or rendered as a single `1.5 px` broken horizontal rule). Never draw receding floor planes or tilted tabletops.

---

## 5. Role-Based Palette & Light/Dark Ground Compatibility

Illustrators must assign **semantic color tokens** (via CSS classes on SVG elements), never arbitrary hex codes. The app swaps token values between light and dark themes at runtime so a single SVG file works in both modes.

### App Ground Reference
- **Light ground:** `#FAF9F6` (canvas) / `#FFFFFF` (card surface)
- **Dark ground:** `#141716` (canvas) / `#1C211F` (card surface)

### Semantic Color Roles

| Token Class | Role & Usage | Light Theme | Dark Theme | Area Budget |
| :--- | :--- | :--- | :--- | :--- |
| `.lp-ink` | Primary contours, major interior lines, high-contrast details | `#1E2B25` | `#DCE5DF` | Linework only (no large fills > 5%) |
| `.lp-ink-subtle` | Secondary detail lines, ledger rules, approved hatch pattern | `#5F7067` | `#84968C` | Secondary lines / ≤ 15% hatch |
| `.lp-surface` | Primary object fills (paper, invoices, cards, hands) | `#FFFFFF` | `#242B28` | 40–60% of object area |
| `.lp-surface-muted` | Secondary fills, cel-shaded planes, folder backs, cast shadows | `#E8ECE9` | `#2F3834` | 20–35% of object area |
| `.lp-ground-wash` | Soft backdrop blob/shape behind `scene` and `hero` | `#EDF2EE` | `#1E2622` | Backdrop only (0% on `spot`) |
| `.lp-pine` | Signature brand anchor (ledger covers, stamps, pine motifs, key buttons) | `#235D43` | `#3F8E6B` | 10–25% (1 focal anchor per asset) |
| `.lp-sage` | Supporting calm accent (tags, tabs, secondary botanicals) | `#8EB59E` | `#557A66` | ≤ 15% |
| `.lp-amber` | Warm highlight accent (coins, alerts, seals, active markers) | `#D98A3C` | `#E39E54` | ≤ 10% (max 1–2 small hits) |
| `.lp-status-warn` | Explicit error/overdue states only (never decorative) | `#C75146` | `#E06C60` | ≤ 10% (status assets only) |

### Light/Dark Compatibility Rules
1. **No pure black or pure white:** `#000000` disappears on dark surfaces; `#FFFFFF` glares on dark surfaces. All tokens sit within the pine-tinted neutral ramp above.
2. **Contrast floor (WCAG 1.4.11):** `.lp-ink` and `.lp-pine` maintain **≥ 3:1** non-text contrast against both light and dark card surfaces (`#FFFFFF` and `#1C211F`).
3. **Silhouette separation:** Because `.lp-surface` is elevated above the dark canvas (`#242B28` vs `#141716`) and always enclosed by `.lp-ink` (`#DCE5DF`), light paper objects never merge into dark backgrounds or invert into harsh neon outlines.
4. **No opacity hacks for shading:** Never use `rgba(0,0,0,0.1)` or `rgba(255,255,255,0.2)` to tint fills—they break contrast when the theme flips. Use `.lp-surface-muted` or `.lp-ground-wash` at `opacity: 1`.
5. **Inline fallbacks:** Every token reference in exported SVGs uses CSS custom properties with light-mode fallbacks (e.g., `stroke="var(--lp-ink, #1E2B25)"`) so assets preview cleanly in standalone tools.

---

## 6. Figure & Character Stance

Full-body human characters are **excluded from the core Ledgerpine system**. Multi-freelancer character illustration is the primary source of proportion drift, facial-style inconsistency, and representation bias.

- **Object-first default:** Tell stories through bookkeeping artifacts and calm botanicals (ledgers, receipts, calculators, folders, stamps, coins, envelopes, pine sprigs, coffee mugs).
- **Hands-only for human action (`scene` and `hero` only):** When an illustration needs to express agency (e.g., reconciling, stamping, filing, handing over a report), show **cropped forearms and hands** entering from the edge of the vignette or resting on the baseline.
  - **Anatomy:** Stylized 5-finger hands with smooth, slightly tapered proportions. Omit fingernails, knuckle creases, and wristbones.
  - **Rendering:** Render hands using `.lp-surface` fill + `.lp-ink` contour (editorial ink-and-paper convention), with sleeves/cuffs in `.lp-pine` or `.lp-surface-muted`. This eliminates skin-tone palette clashes across themes and keeps freelancers visually indistinguishable.
  - **Gesture posture:** Calm, deliberate, unhurried (holding a pen, placing a receipt, resting near a ledger). Avoid exaggerated cartoon gestures (pointing, fist-pumping, thumbs-up, waving).
- **Exception path:** If a future marketing `hero` requires a full character, it must be commissioned outside this spec with a separate art-directed proportion sheet and does not enter the reusable product library.

---

## 7. Detail Density Ceiling for `Spot` (`64 × 64`)

Small spots fail when illustrators shrink `scene`-level detail. Every `spot` asset must pass all numeric ceilings below before acceptance:

| Constraint | Hard Ceiling / Rule |
| :--- | :--- |
| **Object count** | Max **1** primary object + **1** small modifier (e.g., receipt + checkmark badge). Never 3+ objects. |
| **Total visible shapes/paths** | **≤ 12** discrete filled/stroked elements (excluding container `<g>` groups). |
| **Minimum gap between strokes** | **≥ 4 px** on the `64 × 64` artboard (`≥ 2.5 px` at `40 px` rendered size) so parallel lines never fuse on 1x displays. |
| **Minimum feature size** | No dot, dash, or fill shape smaller than **`3 × 3 px`** on the `64 × 64` artboard. |
| **Fake text / ledger lines** | Max **3** horizontal rules (`1.25 px` stroke, `≥ 5 px` vertical spacing). No real glyphs or miniature numbers (except single large symbols like `$`, `%`, or `✓` at `≥ 12 px` cap height). |
| **Prohibited on `spot`** | Ground washes, cast shadows, diagonal hatch patterns, hands/figures, rotated multi-object clusters. |
| **50% Reduction Test (Mandatory)** | Export and inspect at **`32 × 32 px`** on both `#FAF9F6` and `#141716`. The primary subject must be identifiable in under 1 second with zero line fusion. |

---

## 8. Freelancer Delivery & QA Acceptance Contract

Every delivered asset is submitted as a clean SVG and verified against this pass/fail checklist before merge:

1. **Starter template compliance:** Built on the official `spot` (`64×64`), `scene` (`200×160`), or `hero` (`400×240`) artboard with exact safe margins.
2. **Zero hardcoded colors:** Every `fill` and `stroke` uses an approved `.lp-*` class / `var(--lp-*, #fallback)` token; zero hex-only fills, gradients, or alpha-black overlays.
3. **Stroke & path hygiene:** Only approved tier stroke weights (`1.25 / 1.5 / 1.75 / 2.0 px`), `round` caps and joins, no unexpanded brush strokes, no `<filter>` blurs, and SVGO-optimized with unique ID prefixes (`lp-<asset-name>-*`) so `<pattern>` or `<clipPath>` IDs never collide when multiple SVGs render on one page.
4. **Dual-theme proof:** Freelancer provides a side-by-side preview on `#FAF9F6` (light) and `#141716` (dark) at **1× nominal size** (plus `32 × 32 px` for `spot`).
5. **Visual consistency check:** Place the new asset next to 3 existing approved Ledgerpine assets of the same tier; verify matching stroke weight, flat orthographic projection, top-left lighting, and `.lp-pine` / `.lp-amber` area budgets.
