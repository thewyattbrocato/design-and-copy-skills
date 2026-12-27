*Assumptions: Harborline HR is a B2B HR/payroll SaaS web product where trust and clarity matter, shipping primarily on light UI surfaces with current or planned dark-mode support.*

## Ranked Audit (Worst-First)

| Rank | Surface | Current Artwork | Primary Failures | Verdict |
| :--- | :--- | :--- | :--- | :--- |
| **1 (Worst)** | **Billing error banners** | Glossy gradient stock cartoon robot holding a wrench | **Fails the justification gate.** High-anxiety financial failures demand calm clarity and trust; a cheery cartoon robot feels tone-deaf, adds visual noise, and introduces a glossy stock-gradient style found nowhere else. | **Delete immediately.** Do not redraw. |
| **2** | **Pricing page cards** | Flat vector purple rubber-limbed people with giant coins & rockets | **Fails justification + worst SaaS clichés.** Compact comparison cards are high-density decision surfaces where decorative scenes compete with scanning plan differences. Rubber-limbed purple figures, giant coins, and rockets scream generic template and erode HR credibility. | **Delete immediately.** Replace with whitespace, clean typography, or functional UI icons if needed. |
| **3** | **First-run onboarding** | Glossy 3D isometric clay figurines on pastel pedestals | **Severe system & register clash.** Onboarding legitimately earns Scene-tier art, but glossy 3D isometric clay feels toy-like for HR, introduces an incompatible 3D perspective and sheen, is costly to maintain, and creates boxy pastel patches on dark grounds. | **Replace in unified Scene tier.** |
| **4** | **Table view empty states** | Thin 1px B&W hand-drawn ink sketches | **Fragile craft & grammar mismatch.** Calm empty states can earn restrained Scene art (though filtered/zero-result states need only copy), and monochrome ink is closer to a credible tone. However, 1px strokes break down across displays, vanish on dark grounds, and clash with every other surface. | **Replace in unified Scene tier** (and drop art on zero-search/filtered states). |
| **5 (Least urgent)** | **Blog article headers** | Heavy two-color woodcut print textures | **Disconnected editorial sibling.** Blog openers genuinely earn expressive Hero/Editorial art, and tactile print has real character compared to 3D clay or purple blobs. The problem is zero shared DNA (palette, texture ceiling, or framing rules) with the product UI. | **Align last.** Keep editorial voice; anchor to shared palette and crop rules. |

---

## Prioritized Unification Plan

### Phase 1: Immediate Removals (Ship First, Zero Redraws)
Stop the trust damage before commissioning a single new asset.
1. **Billing error banners:** Strip the cartoon robot. Use plain, actionable copy, a functional 16–24px status icon, clear whitespace, and a direct recovery CTA.
2. **Pricing page cards:** Strip the rubber-limbed figures, coins, and rockets. Let typographic hierarchy, spacing, and clear plan differentiation carry the cards.

### Phase 2: Lock a 1-Page System Spec (Before Any Commissioning)
Replace mood adjectives with seven observable rules so every future illustrator produces one recognizable family:

1. **Scale tiers & detail ceilings:**
   - **Spot (~64–112px):** 1–2 simple objects, minimal interior lines, instant silhouette, no background scenery (compact cards, inline callouts).
   - **Scene (~160–320px):** 1 focal subject + light environmental grounding, generous whitespace (first-run onboarding, true empty states).
   - **Hero / Editorial (full-width):** 1 dominant compositional focal point, planned depth, reserved quiet zone for headlines (blog openers, launch announcements).
2. **Medium & stroke grammar:** Standardize on clean vector line-and-fill with subtle tactile restraint (a cohesive bridge toward the blog's editorial confidence). Lock one stroke weight (e.g., `1.75–2px` at 1x) with consistent rounded caps/joins and a minimum stroke floor so nothing collapses at Spot size.
3. **Fill & texture discipline:** Flat fills with restrained two-tone shadow planes in product UI; allow light, controlled grain/print texture only in Hero/Editorial. Explicitly ban glossy 3D sheen, unmotivated airbrush gradients, and heavy drop shadows.
4. **Perspective rule:** Lock **flat orthographic** (zero vanishing point) across all Spot and Scene product art. Reserve loose editorial perspective strictly for Hero/Editorial headers—never mix isometric and flat inside the product.
5. **Role-based palette & light/dark surfaces:** Define 2–3 neutral ink/ground tones plus 1–2 Harborline accents. Require transparent backgrounds (never white sticker boxes on dark mode) and explicit dark-mode token swaps so ink lines never disappear and raster edges carry no light haloes.
6. **Figure & character stance:** Default to **object-led** metaphors for product UI (tactile workplace, scheduling, and document artifacts) to signal reliability. Where human presence is essential (selected onboarding or editorial), require natural proportions, grounded posture, and understated expressions—never rubber limbs or cartoonish mascots.
7. **Quiet zones & crop survival:** Specify headline/copy safe zones and multi-ratio crop survival (e.g., 16:9 blog header + social share card) plus standard SVG / 1x–3x sRGB export rules.

**Starter Do / Avoid rules to include in the spec:**
- **Do:** Pair two concrete workplace objects to express a workflow shift. **Avoid:** Rockets, giant coins, gears, lightbulbs, puzzle pieces, or floating UI cards.
- **Do:** Use plain copy and whitespace on errors, denials, and dense tables. **Avoid:** Mascots or decorative cartoons on high-friction states.
- **Do:** Test every dark-ink asset on both light and dark UI grounds before approval. **Avoid:** Pasting light-background cards or unadapted black lines onto dark surfaces.

### Phase 3: Phased Product Replacement
Do not pause shipping to redraw everything at once; replace high-visibility surfaces in order:
1. **First-run onboarding (Scene tier, ~160–320px):** Replace the 3D clay pedestals with object-led orthographic Scene illustrations that clarify each setup step without competing with the form or CTA.
2. **Table view empty states (Scene tier, ~160–320px):**
   - Keep illustration **only** for true first-time empty canvases (e.g., no employees or payroll runs added yet), redrawn in the unified Scene grammar with light/dark token support.
   - Remove illustrations from filtered/zero-search-result table states; use plain copy and a "Clear filters" action.

### Phase 4: Editorial Alignment (Last)
- **Blog article headers (Hero/Editorial tier):** Retain the tactile print sensibility that gives the blog a distinct point of view, but constrain it to Harborline's role-based palette, lighter texture ceiling, and defined headline quiet zones so editorial reads as the richer sibling of the product UI rather than a separate brand.

### Phase 5: Prevent Future Drift
- **Gate every request:** Require any new illustration request to pass the justification gate (abstract mental model, editorial POV, or calm low-density canvas) before briefing.
- **Enforce four stage gates on commissions:** (1) 2–3 rough concept thumbnails → (2) composition & value rough → (3) color rough tested on light and dark grounds → (4) final production files.
- **Confirm standard licensing fields before signing:** Media/channels, territory, duration, exclusivity, included revision rounds, kill-fee schedule, and illustrator copyright/portfolio retention (confirm exact terms with legal/procurement).
