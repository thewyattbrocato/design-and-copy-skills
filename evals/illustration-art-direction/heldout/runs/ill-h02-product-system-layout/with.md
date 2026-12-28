*Assumptions: Web app delivered in sRGB via tokenized SVG (with optional raster fallback at 1x/2x/3x) across light and dark UI grounds; small-business bookkeeping context prioritizing calm clarity and financial trust.*

---

# Ledgerpine Product Illustration System Specification

This specification locks the observable rules that keep Ledgerpine’s illustration library cohesive across multiple freelance illustrators over time. Mood words ("calm," "warm," "trustworthy") are translated into concrete visual constraints.

## 1. Justification Gate (Where Art Belongs)

Before commissioning or placing an illustration, confirm the surface earns it:
- **Use illustration:** First-run onboarding, full-width empty states, calm milestone confirmations (e.g., books reconciled, quarter closed), and low-density feature-overview headers.
- **Skip illustration (use typography, whitespace, real UI, or a functional diagram):** Bank-sync failures, billing or tax-filing errors, permission denials, dense ledger/transaction tables, compact multi-column comparison grids, and toolbar/nav slots (use 16–24px UI icons there).

---

## 2. Scale Tiers & Detail Density Ceilings

Never scale a Hero down to a Spot slot, and never strand a 24px UI icon inside an empty state. In multi-card rows (e.g., 4–6 narrow cards at ~240px wide), keep every card at the same Spot tier so no card pulls disproportionate weight.

| Tier | Rendered Size (1x) | Authoring ViewBox | Element Budget | Surface Role |
|---|---|---|---|---|
| **Spot** | 64–112px | `96×96px` (8px outer margin) | 1–2 simple physical objects; zero background scenery | Compact feature cards, inline callouts, section markers, list headers |
| **Scene** | 160–320px | `280×200px` (16px outer margin) | 1 focal subject + light grounding (single desk/horizon plane); 30–40% whitespace | Full-width empty states, onboarding cards, modal headers, calm confirmations |
| **Hero** | Full-width banner / opener | `1200×600px` (crop-safe to 4:3 & 16:9) | 1 dominant focal composition + subtle foreground/midground depth; 35–40% reserved quiet zone for copy | Landing headers, major release announcements, editorial/guide openers |

### Spot Detail Density Ceiling (64–112px)
Every Spot asset must pass these hard caps at 64px rendered width:
- **Object cap:** Maximum 2 objects (1 primary + 1 small secondary prop).
- **Shape cap:** Maximum 6 closed filled shapes/color planes total.
- **Line & gap floor:** Minimum `4px` clear gap between parallel strokes at 1x (`96×96` viewBox) so strokes never fuse on non-Retina displays.
- **Zero interior clutter:** No hatching, no woodgrain/paper-noise textures, no background horizons, and **zero readable text or numbers** drawn inside the art.
- **Silhouette check:** Filling the entire Spot solid black must still read as a distinct, recognizable object silhouette at 64px.

---

## 3. Medium & Stroke / Line Grammar

- **Medium:** Clean, crisp vector SVG (editorial ink-and-paper feel). Do not mix raster paint, 3D clay, or sketchy charcoal into product surfaces.
- **Stroke weight (authored at 1x viewBox):**
  - **Spot (`96×96`):** Uniform `1.75px` primary stroke. No secondary thinner strokes.
  - **Scene (`280×200`):** `2px` primary structural stroke; optional `1.25px` secondary interior detail stroke.
  - **Hero (`1200×600`):** `2px–2.5px` primary structural stroke; optional `1.25px–1.5px` interior detail stroke.
  - **Minimum floor:** Never render a stroke thinner than `1.25px` at 1x display size.
- **Stroke geometry:** `stroke-linecap="round"` and `stroke-linejoin="round"` everywhere to keep geometry calm and avoid harsh miter spikes.
- **Consistency rule:** Keep stroke weights unscaled relative to viewBox (`1px` in the SVG equals `1px` CSS at target size). Do not use variable calligraphic brush tapering.

---

## 4. Fill & Texture Rules

- **Fills:** Flat, solid color fills. Use at most **one** hard-edged, geometric shadow plane per object to suggest weight and layering.
- **Texture:**
  - **Spot:** Flat fills only—no grain or halftone.
  - **Scene & Hero:** Optional subtle monochrome paper/risograph grain or fine stipple confined inside clipped shadow planes at **≤8% opacity**.
- **Banned treatments:** Soft airbrush or radial gradients, glossy 3D specular highlights, CSS/SVG drop shadows or outer glows, and translucent overlapping "blob" shapes.

---

## 5. Perspective Rule

- **Locked rule: Flat orthographic (zero vanishing point).**
  - Objects are drawn straight-on (elevation) or flat top-down (plan view), with depth communicated strictly through clean overlapping layers and flat offset shadow planes.
- **Never mix perspectives:** Ban 30° isometric projections, 2-point/3-point perspective foreshortening, and tilted floating UI cards. Mixing isometric objects with flat orthographic drawings is the fastest way to break multi-freelancer cohesion.

---

## 6. Role-Based Palette & Light / Dark Ground Compatibility

Illustrators assign semantic role classes/tokens rather than arbitrary hex codes so one SVG asset adapts cleanly across themes.

| Role Token | Purpose & Area Cap | Light Theme Behavior | Dark Theme Behavior |
|---|---|---|---|
| `ink-primary` | All structural outlines and fine details | Deep warm charcoal / pine-black (≥7:1 on light ground) | Warm off-white / muted bone (never pure `#FFFFFF`; ≥7:1 on dark ground) |
| `surface-paper` | Primary light object plane (ledgers, envelopes, receipts) | Crisp warm off-white / cream | Elevated dark warm slate (clearly stepped above dark UI canvas) |
| `surface-muted` | Secondary neutral plane (folders, desks, folders, hardware) | Soft stone / warm gray | Mid-dark muted slate / charcoal-green |
| `shadow-plane` | Flat geometric shadow & grounding plane | Cool-warm neutral tint (10–15% darker than `surface-muted`) | Deepened neutral shade (anchored to dark UI ground) |
| `accent-pine` | Primary brand focal anchor (**≤20%** of filled area) | Calm forest/pine green | Slightly lighter, desaturated sage-pine (≥3:1 contrast on dark ground, no neon vibration) |
| `accent-warm` | Secondary accent for stamps, brass clips, tabs (**≤10%** of filled area) | Muted ochre / warm amber | Softened warm sand / muted ochre (≥3:1 contrast on dark ground) |

### Light & Dark Ground Rules
1. **Transparent canvas always:** Every SVG and raster export sits on a transparent background. Never place opaque white rectangular "sticker boxes" on dark UI surfaces.
2. **Tokenized theme swap (default):** Deliver SVGs using semantic CSS custom properties (`var(--lp-ink-primary)`, etc.) so light and dark themes swap cleanly without maintaining duplicate artwork.
3. **Intentional cutout exception:** If a future editorial Hero intentionally uses dark ink on a light paper motif, contain it inside a deliberate, architectural or paper-edged shape that belongs to the drawing—never a raw rectangular bounding box.
4. **Contrast & edge check:** Every primary outline and accent silhouette must hit at least **3:1 contrast** against both light and dark UI grounds. For any PNG fallback, inspect at 200% on the dark UI ground to verify zero white anti-aliasing haloes.

---

## 7. Figure & Character Stance

- **Object-led by default (≥90% of library):** Ledgerpine illustrates bookkeeping concepts through tangible, everyday physical objects—linen ledgers, brass binder clips, archival folders, ruled paper, ink stamps, filing tabs, ceramic mugs, pine sprigs, desk lamps.
- **Metaphor discipline:** Skip first-thought financial and SaaS clichés (giant coins, flying dollar bills, rockets, upward arrows, piggy banks, lightbulbs, puzzle pieces, handshakes, floating dashboard screens). Pair two concrete objects to show the shift (e.g., a neatly aligned stack of tagged receipts anchored by a single brass clip).
- **When human presence is needed (≤10%, e.g., accountant collaboration or welcome moments):**
  - Default to **cropped, naturally proportioned hands** interacting with physical objects (passing a folder, stamping a ledger).
  - If a full or half figure appears, use realistic human proportions, grounded everyday attire, calm posture, and understated expressions.
  - **Strictly banned:** Rubber-limbed flat SaaS vectors, elongated pastel arms, tiny heads, faceless figures lounging on oversized laptops, or manic celebratory poses.

---

## 8. Export, Quiet Zones & Freelancer Handoff

- **File format:** Clean, hand-inspected SVG authored at the tier's exact 1x viewBox, with transforms baked, empty layers/editor metadata stripped, and strokes/fills mapped to the six role tokens.
- **Quiet zones & crops:**
  - **Spot / Scene:** Keep all strokes inside the outer margin (`8px` on Spot, `16px` on Scene) so strokes never clip at container edges.
  - **Hero:** Reserve **35–40% unobstructed negative space** on the headline/CTA side and confirm the focal subject survives both `16:9` and `4:3` crops without slicing key objects.
- **Stage-gate check:** All freelancer commissions follow 4 gates—(1) 2–3 concept thumbnails → (2) orthographic composition/value rough (tested at 64px if Spot) → (3) dual-theme light/dark color rough → (4) tokenized final SVG.

### Quick Do / Avoid Reference for Contributors

| Do | Avoid |
|---|---|
| Pair 1–2 concrete physical bookkeeping objects in flat orthographic view | Mix isometric desks with flat icons, or draw floating UI screens |
| Keep Spot art to ≤6 color planes with clear 4px gaps between strokes | Shrink a detailed Scene into an 80px card or add paper grain to Spots |
| Map every stroke and fill to the 6 role tokens and test on dark ground | Leave dark ink unadapted on dark UI or paste a white box behind the art |
| Use restrained, object-led metaphors for calm product moments | Put cheerful cartoons on bank-sync errors, failed payments, or dense tables |
