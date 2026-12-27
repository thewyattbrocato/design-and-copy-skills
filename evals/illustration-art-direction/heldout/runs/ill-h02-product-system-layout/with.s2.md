*Assumes a responsive web product UI (desktop and mobile) shipping on warm light (`#FAF9F6`–`#FFFFFF`) and deep slate-charcoal dark (`#141817`–`#1E2422`) surfaces, with theme-tokened SVG as the primary asset format.*

---

# Ledgerpine Product Illustration System Specification

## 0. Justification Gate (Where Art Belongs)

Use illustration only when it clarifies an abstract bookkeeping workflow, softens a low-density empty state, or anchors an onboarding/marketing moment.

- **Illustrate:** First-run onboarding, empty states (zero invoices, clean reconciliation queue), confirmation moments (books closed for the quarter), and marketing/launch headers.
- **Skip illustration (use typography, whitespace, or real UI):** High-anxiety states (payment failures, tax-filing errors, bank-sync breaks, permission denials), dense financial tables, compact multi-column comparison grids, and toolbar/nav controls (`16–24px` belong to UI iconography).

---

## 1. Scale Tiers & Detail Density Ceiling

Size dictates simplification. Never shrink a Scene or Hero into a compact card, and never strand a `24px` UI icon inside a full-width empty state.

| Tier | Rendered Size | Canonical Artboard | Element Budget | Surface & Role |
|---|---|---|---|---|
| **Spot** | `64–112px` | `96×96px` (`1:1`) | **1–2 simple objects**, zero background scenery | Compact feature cards, inline callouts, section headers, list empty markers |
| **Scene** | `160–320px` | `280×200px` (`7:5`) | **1 focal subject** + light grounding plane (desk edge, shelf, shadow), generous whitespace | Full-width empty states, onboarding cards, modal headers, milestone confirmations |
| **Hero** | Full-width (`600px+`) | `640×360px` (`16:9`) | **1 dominant focal anchor** + planned environmental depth + reserved copy quiet zone | Landing heroes, release announcements, long-form editorial openers |

*Grid rule:* In 4–6 card grids (e.g., ~240px-wide cards), lock every card to the same Spot tier (or use UI icons/real UI snippets) so no single card pulls disproportionate weight.

### Small Spot Detail Density Ceiling (`64–112px`)
Every Spot asset must pass these hard limits before sign-off:
1. **Object cap:** Maximum **2 concrete objects** (e.g., a stamped receipt tucked into a binder clip). No horizon lines, plants, desks, or background shapes.
2. **Shape & line cap:** Maximum **6–10 distinct filled/stroked regions** total; interior detail lines must be fewer than 5.
3. **Minimum gap:** Maintain at least **`3px` of clear space** between parallel strokes at `96px` so contours never fuse at `64px`.
4. **Zero micro-text:** No readable words, fake ledger numbers, or miniature UI chrome inside the drawing (use 2–3 simple abstract bars to suggest ledger rows).
5. **Thumbnail test:** Silhouette and subject must read in under 1 second when scaled to **`48×48px`**.

---

## 2. Medium & Stroke / Line Grammar

- **Medium:** Clean geometric-editorial vector (**SVG primary**). No 3D clay/renders, no painterly brush textures, no hand-jittered pencil lines, and no mixing mediums across tiers.
- **Stroke weight (monoline):**
  - **Primary exterior & structural contours:** `2px` at canonical artboard scale (`96px` Spot / `280px` Scene / `640px` Hero scaled consistently per tier).
  - **Secondary interior detail lines:** `1.25px` (folds, ledger rulings, stitching, tab dividers).
  - **Minimum rendered floor:** Never allow any stroke to render thinner than **`1.25px`** at the smallest target display size (ban `0.5px` hairlines that break on standard-DPI monitors).
- **Caps, joins, and corners:**
  - `stroke-linecap: round` and `stroke-linejoin: round` across all paths.
  - Apply subtle `2–4px` corner rounding on rectilinear forms (ledgers, envelopes, calculators, cards) so forms read as tactile paper/hardware rather than rigid CAD geometry—never puffy or blobby.
- **Line economy:** Keep outer silhouettes continuous so objects anchor cleanly on both light and dark surfaces. Use open/implied breaks on interior seams rather than double-stroking adjacent shapes.

---

## 3. Fill & Texture Rules

- **Fills:** Flat, 100% opaque solid fills mapped to the role-based palette.
- **Shading:** At most **one flat tonal shadow plane** per major object (hard-edged geometric shape, e.g., the cast shadow under a folded flap or resting object).
- **Texture:**
  - **Spot tier:** Zero texture (pure flat fills + crisp strokes only; grain muddies silhouettes at `64–112px`).
  - **Scene & Hero tiers:** Optional single subtle paper/risograph grain or fine dot pattern sourced exclusively from Ledgerpine's shared starter SVG kit at **≤ 10% opacity**. Contributors may not introduce custom brushes or ad-hoc noise filters.
- **Banned:** Soft airbrush gradients, multi-stop color ramps, glossy 3D highlights, blurred drop shadows, and outer glows.

---

## 4. Perspective Rule

- **Locked rule:** **Flat orthographic front/side elevation** (zero vanishing point).
- **Depth cues:** Create modest 2.5D layering strictly through overlapping planes, stacked paper edges, and flat offset shadow planes.
- **Strict prohibition:** Never introduce isometric (`30°`) projection, 2- or 3-point vanishing perspective, or exaggerated editorial tilt. Mixing isometric objects with flat orthographic art is the fastest cause of library drift.

---

## 5. Role-Based Palette & Light / Dark Ground Compatibility

Contributors must assign colors strictly by **semantic role** (using CSS custom properties in SVG: `var(--lp-illus-*)`) rather than arbitrary hex values. Exact hexes bind to Ledgerpine's core design tokens; reference pairings below establish the value relationships:

| Token Role | Light Theme Role (Ref) | Dark Theme Role (Ref) | Usage & Area Budget |
|---|---|---|---|
| `--lp-illus-ink` | Deep charcoal-pine (`#1C2621`) | Soft warm alabaster (`#E6EBE8`) | All primary/secondary strokes and high-contrast details |
| `--lp-illus-paper` | Warm crisp paper (`#FFFFFF` / `#F7F5F0`) | Elevated slate-pine (`#252E2A`) | Primary object fills (pages, receipts, envelopes, cards) |
| `--lp-illus-muted` | Warm stone (`#E5E2DA`) | Deep muted sage-slate (`#323E38`) | Secondary surfaces, back planes, and flat geometric shadows |
| `--lp-illus-accent-pine` | Calm evergreen (`#2A6B52`) | Lifted sage-pine (`#4EA882`) | Primary focal anchor (binder spine, check seal, key tab) — **≤ 25% of filled area** |
| `--lp-illus-accent-warm` | Muted ochre (`#C78D3B`) | Soft amber (`#DDA859`) | Single secondary highlight (brass clip, stamp, bookmark) — **≤ 10% of filled area** |

### Light & Dark Ground Compatibility Rules
1. **Transparent grounds always:** Export every asset on a fully transparent canvas. Never place opaque white or tinted rectangular "sticker boxes" behind artwork on dark UI surfaces.
2. **Automatic token swap:** SVGs must reference the 5 semantic CSS custom properties above (with light-mode fallback values) so ink and paper values invert cleanly without vanishing outlines or glaring white blocks on dark screens.
3. **Contrast check:** Verify every asset directly against both light (`#FAF9F6`) and dark (`#141817`) grounds at `1x` and `2x`. Primary contours (`--lp-illus-ink`) and focal accents must maintain **≥ 3:1 contrast** against their immediate ground.
4. **No dark-mode haloes:** If a raster fallback (PNG) is ever required for email/OG cards, export separate light- and dark-matted versions—never rely on semi-transparent anti-aliased light edges over dark UI.

---

## 6. Figure & Character Stance

- **Object-led by default (90%+ of library):** Ground metaphors in quiet, tactile physical objects of small-business bookkeeping—bound ledgers, brass paper clips, rubber stamps, tabbed folders, coffee cups, desk lamps, folded receipts, cedar/pine desk surfaces, and restrained botanical sprigs.
- **When people appear (Hero & rare collaborative Scenes only):** Restrict to moments where human partnership is the literal subject (e.g., inviting an accountant). Use **natural, grounded human proportions**—preferably partial framing (hands placing a stamped folder, a realistic-proportioned shop owner at a counter) with calm posture, everyday attire, and understated expressions.
- **Banned tropes:** Faceless rubber-limbed SaaS vector figures, tiny heads with elongated pastel arms, people floating around giant UI cards, rockets, lightbulbs, giant gears, puzzle pieces, handshakes, and cheery mascots.

---

## 7. Quiet Zones, Framing & Freelancer Handoff

- **Internal artboard padding:** `8px` on Spot (`96×96px`), `16–20px` on Scene (`280×200px`). Never let strokes touch or clip the viewBox edge.
- **Hero quiet zone & crop survival:** Reserve **35–40%** of the Hero canvas as clean negative space on the headline/CTA side. Keep the primary focal object within the central `4:3` safe zone so `16:9` heroes survive tighter container crops without slicing the subject.
- **SVG hygiene:** Clean integer `viewBox`, no embedded bitmaps, no unexpanded blur/drop-shadow filters, and semantic class/token hooks (`lp-ink`, `lp-paper`, `lp-muted`, `lp-pine`, `lp-warm`).
- **Four-gate commission check:** Require sign-off at (1) **2–3 concept thumbnails** (metaphor + silhouette), (2) **composition & value rough** (perspective, density ceiling, quiet zone), (3) **color rough** (tested on both light and dark UI grounds), and (4) **final tokenized SVG**.

### Quick Do / Avoid Summary for Contributors

| Do | Avoid |
|---|---|
| Pair 1–2 concrete bookkeeping objects in flat orthographic elevation | Mixing isometric desks with flat front-facing icons |
| Keep Spots under 10 shapes with `≥ 3px` gaps and zero texture | Shrinking detailed Scenes or grainy art into `80px` cards |
| Map every fill and stroke to the 5 semantic light/dark tokens | Hardcoding dark hex outlines that disappear on dark themes, or adding white boxes |
| Leave errors, denials, and dense tables to clear typography | Placing playful artwork on billing failures or data tables |
