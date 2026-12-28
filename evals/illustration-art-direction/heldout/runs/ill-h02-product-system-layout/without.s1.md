# Ledgerpine Product Illustration System Specification

This specification defines enforceable visual, geometric, and technical rules so multiple freelance illustrators can produce assets over time that read as a single system across Ledgerpine’s light and dark themes.

---

## 1. Scale Tiers

All master files are authored at **1:1 CSS pixels** so stroke weights, corner radii, and minimum gaps remain identical across tiers without mental conversion.

| Tier | Master `viewBox` | UI Display Range | Safe Margin | Subject Budget | Typical UI Placement |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Spot** | `64 × 64` | `48–80 px` | `4 px` all sides | 1 primary object + ≤ 2 micro-accents | Inline empty states, settings rows, confirmation modals, feature bullets |
| **Scene** | `240 × 180` | `180–280 px` | `12 px` all sides | 1 focal cluster (2–3 interlocking objects) + 1 ground shape | Full-panel empty states, onboarding cards, error/404 states, report placeholders |
| **Hero** | `480 × 320` | `360–560 px` | `16 px` all sides | 1 focal vignette (3–5 objects, optional cropped hands) + 1–2 layered ground shapes | Welcome screens, billing/plan headers, major feature announcements |

**Tier scaling rules:**
- Never scale a **Scene** down into a **Spot** slot, or scale a **Spot** up past `80 px`. Each tier has its own density and framing.
- **Silhouette clarity:** Every asset must sit cleanly on a transparent canvas (no opaque bounding rectangle). **Scene** and **Hero** assets anchor to an implied horizontal baseline (`y = 80%–85%` of artboard height); **Spot** assets float optically centered.

---

## 2. Medium & Stroke / Line Grammar

- **Medium:** Pure vector SVG. No raster textures, embedded PNGs, SVG filters, blurs, or blend modes.
- **Line weight (locked at 1:1 display):**
  - **Primary contour:** `2 px` — all outer silhouettes and structural object edges.
  - **Secondary interior detail:** `1.5 px` — ruled ledger lines, receipt text bars, fold marks, subtle creases.
  - **Prohibited:** Hairlines (`< 1.5 px`), heavy outlines (`> 2 px`), tapered/calligraphic/variable-width strokes, and sketchy double-traced lines.
- **Caps, joins, and alignment:**
  - `stroke-linecap="round"`, `stroke-linejoin="round"`, centered stroke alignment.
  - Never use sharp unrounded corners on primary objects. Minimum corner radius: `2 px` on small interior details, `4 px` on cards/papers/folders, `6–8 px` on large containers.
- **Line breaks:** Outer silhouettes must be **closed paths**. Deliberate open gaps (`4–6 px` wide) are permitted only on secondary interior lines (e.g., a shelf line or subtle fold).
- **Curve discipline:** Use circular arcs and minimal-node cubic Béziers. Avoid organic hand-drawn wobble or irregular jitter.

---

## 3. Fill & Texture Rules

- **Flat fills only:** Every filled region uses a single solid semantic color token. No linear gradients, radial gradients, meshes, drop shadows, or opacity overlays (`rgba`).
- **Stroke-bound fills:** Fills must align cleanly to their enclosing `2 px` stroke. No offset/misregistered risograph-style fill shifts.
- **Hard-edged tonal depth:** Depth within an object is limited to **at most one** hard-edged flat shadow or recess plane using `illu-surface-muted` (zero blur, zero feathered edges).
- **Texture rules:**
  - **Spot:** Zero texture or pattern fills.
  - **Scene & Hero:** Optional single geometric texture—either `45°` crisp `1.5 px` hatch lines spaced `6 px` apart, or uniform `2 px` dots on a `6 px` grid—used in `illu-surface-muted` or `illu-brand-primary` and covering **≤ 15%** of any single object’s surface area.

---

## 4. Perspective Rule

- **Projection:** **Flat orthographic elevation** (straight-on 2D front view).
- **Depth mechanism:** Communicate depth exclusively through **layered overlap** across at most **3 planes**:
  1. **Background plane:** Unstroked `illu-ground-shape` backdrop (Scene and Hero only).
  2. **Midground plane:** Primary subject resting on the horizontal baseline.
  3. **Foreground plane:** Overlapping secondary object or micro-accent (e.g., a coin, receipt slip, or pine sprig).
- **Explicit prohibitions:**
  - No isometric (`30°`) grids or extruded 3D boxes.
  - No 1-, 2-, or 3-point vanishing perspective or foreshortening.
  - No tilted ground planes or Dutch angles (small loose items like a floating coin or receipt corner may rotate up to `±12°` around the Z-axis only).

---

## 5. Role-Based Palette & Light / Dark Ground Compatibility

Illustrators **never author separate dark-mode files** and **never hardcode raw hex values** without a CSS custom property. Every SVG references semantic tokens (with light-theme hex fallbacks) so a single file adapts automatically to both themes.

| Token Role | Purpose & Area Budget | Light Theme (`#F8F9F7` / `#FFFFFF` ground) | Dark Theme (`#121816` / `#18201D` ground) |
| :--- | :--- | :--- | :--- |
| `--illu-ink` | All `2 px` / `1.5 px` strokes and solid micro-dots | `#1B2A24` (Deep Pine Ink) | `#D8E3DD` (Soft Mist — avoids `#FFF` halation) |
| `--illu-surface` | Primary object fills (paper, ledgers, envelopes) | `#FFFFFF` | `#222D28` |
| `--illu-surface-muted` | Secondary fills, folded backs, hard-edged shadow planes | `#E5ECE8` | `#2D3B35` |
| `--illu-ground-shape` | Unstroked backdrop blob/arch behind Scene & Hero | `#EDF2EE` | `#1A231F` |
| `--illu-brand-primary` | Primary focal accent (pine green); **10–20%** of asset area | `#2D6A4F` | `#52A37C` |
| `--illu-brand-secondary` | Warm counterbalance (parchment/sand); **≤ 15%** of asset area | `#D8B888` | `#C2A070` |
| `--illu-accent-status` | Micro-accents (checkmarks, tags, seals); **≤ 5%** of asset area | `#C97A5B` (Muted Clay) | `#DC8E70` |

**Light / Dark compatibility rules:**
1. **No sticker-white fills:** Paper and cards must use `--illu-surface`, never raw `#FFFFFF`, so they recede naturally into dark surfaces instead of glowing as white cutouts.
2. **No alpha-black/alpha-white shading:** Transparent overlays look muddy in dark mode; always use `--illu-surface-muted`.
3. **Contrast floor (both themes):**
   - `--illu-ink` against app ground and `--illu-surface`: **≥ 4.5:1**.
   - `--illu-brand-primary`, `--illu-brand-secondary`, and `--illu-accent-status` against app ground and `--illu-surface`: **≥ 3:1** (WCAG 1.4.11 non-text contrast).
4. **Dual-ground QA check:** Every deliverable must be previewed on both `#FFFFFF` and `#121816` backgrounds before approval.

---

## 6. Figure & Character Stance

Full-body illustrated characters drift rapidly across freelancers (head-to-body ratios, facial expressions, clothing, and skin-tone balance). Ledgerpine eliminates this drift with a strict **object-led** stance:

- **Default (all Spots, ≥ 85% of Scenes):** **No human figures.** Tell stories through calm bookkeeping and small-business artifacts—ledgers, receipts, index tabs, rubber stamps, folders, coins, coffee cups, desk lamps, and restrained pine/botanical motifs.
- **Permitted human presence (Hero and select onboarding Scenes only):** **Cropped hands and forearms only.** Never depict heads, faces, torsos, or full-body characters.
- **Hand construction rules:**
  - Simplified geometric silhouette (smooth rounded palm + thumb + 3 simplified fingers; no knuckles, fingernails, or anatomical shading).
  - Forearm must terminate cleanly at a sleeved cuff or behind a foreground object/ground-shape edge (never floating severed wrists).
  - **Fill rule:** Hands use `--illu-surface` (matching the editorial monochrome-plus-accent system) with sleeves in `--illu-brand-primary` or `--illu-surface-muted`. This keeps skin-tone representation neutral and guarantees dark-mode contrast without a separate skin-tone token matrix.
- **Gesture & emotional tone:** Deliberate, quiet actions (placing a receipt, resting a pen, sliding a tab into a folder). No celebratory jumping, thumbs-up, pointing fingers, or cartoon motion lines/sweat drops.

---

## 7. Detail Density Ceiling for Small Spot Sizes (`64 × 64` master)

Spots fail when they try to compress a Scene into an icon-sized box. Every Spot must pass all six hard ceilings:

| Constraint | Hard Ceiling |
| :--- | :--- |
| **Focal objects** | `1` primary object + at most `2` micro-accents (e.g., 1 small leaf + 1 coin or sparkle) |
| **Vector primitive / path count** | **≤ 20 total SVG paths/shapes** (≤ 12 closed filled shapes) |
| **Active color roles** | **≤ 3 roles** per Spot: `--illu-ink`, one neutral (`--illu-surface` or `--illu-surface-muted`), and **at most 1** accent (`--illu-brand-primary` or `--illu-brand-secondary`) |
| **Minimum enclosed gap / counter** | **≥ 4 px** between adjacent strokes so lines never plug at `48 px` |
| **Minimum standalone element** | **≥ 3 px** diameter (no 1–2 px confetti or dust dots) |
| **Texture & backdrop** | **0** patterns/hatches; at most `1` simple unstroked geometric backdrop shape (circle/rounded square) or none |

**Required legibility gate:** Every Spot must remain recognizable in silhouette when viewed at **`32 × 32 px`** (50% of master size) on both light and dark grounds.

---

## 8. Freelancer Handoff & QA Checklist

Before submitting any SVG asset, verify:
- [ ] Master artboard matches exact tier `viewBox` (`64×64`, `240×180`, or `480×320`) with no `width`/`height` attributes hardcoded on `<svg>`.
- [ ] Strokes remain **live `<path>` strokes** (`2 px` primary, `1.5 px` secondary, round cap/join)—do not outline/expand strokes—so CSS token swapping and crisp rendering stay intact.
- [ ] All `fill` and `stroke` values use the 7 `--illu-*` CSS variables with light-mode hex fallbacks (e.g., `stroke="var(--illu-ink, #1B2A24)"`).
- [ ] Zero gradients, filters, masks, `<style>` global collisions, embedded rasters, or raw `#FFFFFF` / `#000000` fills.
- [ ] Optimized via SVGO (preserving `viewBox` and CSS variables) and verified visually on both `#FFFFFF` and `#121816` grounds.
