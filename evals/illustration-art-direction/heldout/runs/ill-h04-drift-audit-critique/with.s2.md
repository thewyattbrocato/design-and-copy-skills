*Assumption: Harborline HR is a B2B HR/people-ops web application with a public marketing site and blog, supporting (or planning to support) both light and dark UI surfaces.*

---

## 1. Ranked Audit (Worst-First)

### 1. Billing error banners — Glossy gradient stock cartoon robot with a wrench
- **Verdict:** **Delete — do not redraw.**
- **Justification gate:** **Fails.** High-anxiety financial and billing failures should never carry playful or decorative artwork. Calm typography, whitespace, a functional 16–20px status icon, and a clear recovery action outperform illustration here.
- **Core defects:**
  - **Tone-deaf emotional register:** A cheerful stock cartoon trivializes a payment failure that could disrupt payroll or account access, actively eroding B2B trust.
  - **Visual clash:** Glossy airbrush gradients and cartoon rendering collide with every other surface in the product.

### 2. Pricing page cards — Flat vector purple rubber-limbed people with giant coins and rockets
- **Verdict:** **Strip immediately; keep typographic (or revisit only with minimal Spot marks if truly needed).**
- **Justification gate:** **Fails.** Pricing cards are dense comparison surfaces where tier differentiation, numbers, and scannability must win. Multi-object decorative scenes add visual noise to a high-stakes conversion page.
- **Core defects:**
  - **Peak SaaS cliché:** Rubber-limbed purple figures, oversized coins, and growth rockets signal generic template software rather than a dependable HR partner.
  - **Tier mismatch:** Cramming multi-element scenes into narrow pricing cards causes visual clutter and uneven card weight.

### 3. First-run onboarding — Glossy 3D isometric clay figurines on pastel pedestals
- **Verdict:** **Retire and redraw into the unified system.**
- **Justification gate:** **Passes.** First-run onboarding is a calm, low-density canvas where a **Scene**-tier illustration (~160–320px) genuinely helps clarify the product's mental model.
- **Core defects:**
  - **Severe grammar & perspective clash:** Rendered 3D isometric clay introduces an incompatible medium and perspective alongside 2D linework and print textures—the fastest driver of library drift.
  - **Register & maintenance drag:** Toy-like pastel figurines undercut HR credibility, are slow/expensive to extend across new flows, and are brittle on dark grounds (prone to harsh bounding boxes or muddy edges).

### 4. Empty states in table views — Thin 1px black-and-white hand-drawn ink sketches
- **Verdict:** **Prune from dense tables; replace remaining empty states in the unified system.**
- **Justification gate:** **Conditional.** Full-page empty states earn a restrained **Scene** or **Spot** illustration; compact or secondary data tables are better served by plain copy and a single CTA.
- **Core defects:**
  - **Technical fragility:** Unmodulated 1px black strokes alias or collapse at smaller sizes and feel unfinished next to the rest of the UI.
  - **Dark-mode failure:** 1px black ink vanishes on dark surfaces unless ink tokens are explicitly swapped or intentionally framed.

### 5. Blog article headers — Heavy two-color woodcut print textures
- **Verdict:** **Keep for now; harmonize last.**
- **Justification gate:** **Passes.** Long-form editorial openers (**Hero / Editorial** tier) earn opinionated artwork with a clear point of view.
- **Core defects:**
  - **Brand disconnect, not craft failure:** Unlike the robot or rubber-limbed vectors, two-color woodcut print avoids generic SaaS tropes and has real visual authority. Editorial surfaces can legitimately carry a wider expressive range than in-app UI, *provided* they share a clear boundary. Right now, however, the blog shares zero palette, tonal discipline, or visual DNA with the product.

---

## 2. Target Base System (1-Page Spec Before Redrawing)

Lock these **seven observable dimensions** before commissioning a single replacement asset so future work does not drift again:

1. **Scale tiers & detail ceilings:**
   - **Spot (~64–112px):** 1–2 simple objects, minimal interior lines, instant silhouette, no background scenery (compact cards, inline callouts).
   - **Scene (~160–320px):** 1 focal subject + light environmental grounding and generous breathing room (first-run onboarding, full-width empty states).
   - **Hero / Editorial (full-width):** 1 dominant compositional focal point, planned depth, and reserved negative space for headlines (blog openers, launch banners).
2. **Medium & stroke grammar:** Commit to one cohesive 2D vector foundation (flat shapes with crisp, locked stroke weight—e.g., 1.5–2px floor at smallest rendered size, consistent round or square caps/joins—paired with optional restrained tactile print grain). This cleanly bridges in-app UI to the blog's print sensibility.
3. **Fill & texture discipline:** Flat fills plus restrained two-tone shadow planes or subtle controlled grain. Explicitly ban glossy 3D sheen, soft airbrush gradients, and unmotivated drop shadows.
4. **Perspective rule:** Lock **flat orthographic** (zero vanishing point) across all product UI art. Do not mix isometric objects with flat drawings.
5. **Role-based palette & light/dark surfaces:** Define 2–3 neutral ink/ground tones + 1–2 functional brand accents. Export on transparent backgrounds (no white sticker boxes on dark UI), define explicit light/dark ink and fill token swaps for SVGs, and verify anti-aliased edges on dark grounds for any raster editorial assets.
6. **Figure & character stance:** **Object-led by default**—tactile workplace, organizational, and human-scale metaphors fit a high-trust HR/payroll domain better than mascots. If people appear in onboarding or editorial art, require grounded, natural human proportions and understated expressions.
7. **Quiet zones & crop survival:** Reserve explicit copy-free margins on onboarding cards and blog headers, and require Hero/Editorial art to survive both 16:9 web headers and social-card crops without losing the focal point.

**Anchor Do / Avoid rules for the spec:**
- **Do:** Use concrete, domain-grounded objects and quiet negative space to clarify calm product moments. **Avoid:** Rockets, giant coins, floating UI cards, lightbulbs, wrenches, or rubber-limbed figures.
- **Do:** Keep error, billing, and dense comparison surfaces typographic and calm. **Avoid:** Mascots or decorative cartoons on high-friction states.
- **Do:** Allow the blog's Hero/Editorial tier heavier print texture while sharing the brand's role-based palette. **Avoid:** Letting marketing, product, and content teams invent separate visual mediums.

---

## 3. Practical, Prioritized Unification Plan

Do not pause shipping to redraw everything at once. Remove trust-breaking clutter first, lock the spec, then phase replacements by visibility.

### Phase 1: Immediate Subtraction (Week 1 — Zero art budget)
1. **Billing error banners:** Delete the cartoon robot. Replace with clear diagnostic copy, a standard 16–20px functional error icon, and a direct recovery CTA.
2. **Pricing page cards:** Remove the purple rubber-limbed vector scenes. Tighten typographic hierarchy, plan differentiation, and whitespace so the page converts on clarity rather than decoration.
3. **Table empty state audit:** Strip the 1px ink sketches out of narrow, nested, or secondary tables where plain copy + a primary action is clearer; keep a shortlist of high-visibility full-page empty states slated for Phase 3.

### Phase 2: Publish the 1-Page System Spec & Intake Gate (Weeks 2–3)
1. **Lock the 7 dimensions** above in a single-page guide with 2–3 visual Do/Avoid pairs and explicit light/dark surface test swatches.
2. **Add a justification gate** to design reviews: any request for new artwork must prove why plain copy, whitespace, real product UI, or a diagram will not do the job better.
3. **Standardize commission briefs** for freelancers or internal illustrators around four sequential sign-offs—*(1) 2–3 rough concept thumbnails → (2) composition/value rough → (3) color rough → (4) final files*—with commercial licensing fields (channels, territory, duration, exclusivity, revision rounds, kill fee, and portfolio/copyright terms) confirmed before kickoff.

### Phase 3: Unify Core Product Surfaces (Weeks 4–6)
1. **First-run onboarding (Priority 1):** Replace the 3D isometric clay pedestals with a cohesive **Scene**-tier set (~160–320px) built in the new flat orthographic 2D grammar.
2. **Remaining table empty states (Priority 2):** Replace the surviving 1px black-and-white sketches with matched **Scene/Spot** assets using the locked stroke floor and verified light/dark token swaps.

### Phase 4: Harmonize Blog / Editorial Headers (Weeks 7+ / Rolling)
1. **Keep existing woodcut headers live** so content velocity is unaffected.
2. **Adopt the harmonized Editorial spec for all new posts:** Preserve the tactile two-color print character (so the blog stays distinctive rather than generic SaaS), but bind it to Harborline HR's role-based palette, reserved headline quiet zones, and crop-safe framing so blog and product read as intentional siblings.
3. **Selectively refresh** only the top 5–10 evergreen/high-traffic articles if their older headers clash sharply with the updated palette.
