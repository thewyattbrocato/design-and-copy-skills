*Assumptions: Harborline HR is a B2B web product with a public marketing site and blog, shipping primarily on light UI surfaces with likely or future dark-mode support.*

## Audit: Ranked Worst-First

Every surface is evaluated first against the **justification gate** (does this moment earn artwork at all?) and then against **trust, visibility, tier fit, and system coherence**.

| Rank | Surface | Current Art | Justification Gate | Primary Defects | Disposition |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1 (Worst)** | **Billing error banners** | Glossy gradient stock cartoon robot holding a wrench | **Fail** — high-anxiety financial failure | Breaks user trust with tone-deaf cartoon cheer during a payment failure; uses a generic stock cliché ("robot with wrench"); glossy gradient finish clashes with every other surface. | **Delete immediately.** Do not redraw. |
| **2** | **Pricing page cards** | Flat vector purple rubber-limbed people with giant coins & rockets | **Fail** (dense comparison cards) | Highest-visibility revenue surface wearing peak generic SaaS clichés (rubber limbs, giant coins, rockets). Multi-character scenes crammed into narrow cards create visual noise that competes with plan scanning. | **Retire immediately.** Default to typography and whitespace (or restrained Spot marks only if cards have generous room). |
| **3** | **First-run onboarding** | Glossy 3D isometric clay figurines on pastel pedestals | **Pass** (Scene tier) | High-traffic first impression inside the app, but fixed-isometric 3D clay introduces an incompatible perspective, toy-like pastel register, and glossy sheen that undermines HR/payroll credibility and is expensive to maintain. | **Replace in Phase 2** with unified Scene-tier art. |
| **4** | **Empty states in table views** | Thin 1px B&W hand-drawn ink sketches | **Conditional Pass** (full-width tables only) | Fragile 1px black hairlines break down on resize, vanish on dark surfaces without theme adaptation, and lack brand palette integration. Still clashes with Surfaces 1, 3, and 5—though its restraint is closer to a credible HR tone. | **Migrate in Phase 2** into the unified Scene grammar; strip art from compact/dense sub-tables. |
| **5 (Least urgent)** | **Blog article headers** | Heavy two-color woodcut print textures | **Pass** (Hero / Editorial tier) | Strongest craft and point of view in the set. Editorial art legitimately allows a broader expressive range than in-app UI; the only flaw is the lack of a defined editorial boundary and shared palette tying it back to the product. | **Keep for now; align last (Phase 3)** via shared palette and editorial rules. |

---

## Target Unification Spec (Lock Before Redrawing)

Rather than inventing a sixth style, unify around **clean, flat-orthographic vector ink with restrained two-tone fills** for product UI, and treat the blog's **two-color woodcut print** as an intentional **Hero/Editorial** extension of the same family. Lock these seven observable dimensions in a 1-page guide so future commissions cannot drift:

1. **Scale tiers & detail ceilings**
   - **Spot (~64–112px):** 1–2 simple objects, minimal interior lines, instant silhouette, zero background scenery. *(Optional spacious card headers, inline callouts.)*
   - **Scene (~160–320px):** 1 focused focal subject with light grounding and generous whitespace. *(First-run onboarding, full-width table empty states.)*
   - **Hero / Editorial (full-width):** 1 dominant focal point, deliberate negative space for headlines, multi-ratio crop safety. *(Blog article openers.)*
2. **Medium & stroke grammar:** Clean vector ink for product tiers with a **minimum stroke floor of 1.5–2px** at 1× (retiring fragile 1px hairlines) and one locked cap/join style (e.g., crisp square/miter or subtly rounded—never mixed). Tactile print/woodcut texture is reserved strictly for Hero/Editorial.
3. **Fill & texture discipline:** Flat fills and restrained two-tone shadow planes in product UI. Ban glossy 3D sheen, soft airbrush gradients, and heavy drop shadows across all surfaces.
4. **Perspective rule:** Lock **flat orthographic** perspective across all product UI (no isometric 3D mixed with flat drawings). Loose editorial perspective is permitted only inside the blog Hero tier.
5. **Role-based palette & light/dark surfaces:** Define 2–3 neutral ink/ground tones + 1–2 brand accents shared across product and blog. Export on transparent backgrounds only (never white sticker boxes on dark UI). Pair every dark-ink stroke and mid-tone fill with explicit dark-surface token swaps so lines never vanish or halo.
6. **Figure & character stance:** **Object-led by default** for HR workflows, tables, and plans (tactile workplace/organizational metaphors rather than mascots). Where human connection is central (selective onboarding or editorial essays), use grounded, proportionate figures with understated posture—never elongated rubber limbs.
7. **Quiet zones & crop survival:** Reserve clean margins where headlines or CTAs sit, test thumbnail readability at ~120–160px wide, and require zero tiny readable text drawn inside illustrations.

**Do / Avoid guardrails for the 1-page spec:**
- **Do** use concrete, object-led metaphors (e.g., an uncluttered desk tray, a neatly tabbed ledger, an open doorway with clear light) matched to a calm, trustworthy HR register.
- **Avoid** first-thought SaaS tropes (rockets, giant coins, lightbulbs, puzzle pieces, handshakes, smiling robots) and decorative art on error, denial, or billing-failure states.

---

## Prioritized Unification Plan

Do not pause product shipping to redraw all five surfaces at once. Sequence removals first, then lock the spec, then phase replacements by visibility and trust impact.

### Phase 0: Immediate Cleanup (No New Art Needed)
- **Billing error banners:** Remove the cartoon robot completely. Replace with clear, calm error copy, whitespace, a functional UI alert icon (from your standard 16–24px icon set), and a direct recovery action.
- **Pricing page cards:** Strip the purple rubber-limbed vectors, coins, and rockets. Let typography, plan hierarchy, and whitespace carry the comparison. *(Only add Spot-tier object marks later if cards have wide breathing room and testing shows a need.)*
- **Freeze drift:** Pause all ad-hoc stock downloads and new 3D commissions until Phase 1 is published.

### Phase 1: Lock the 1-Page System Spec
- Publish the 7-dimension spec above with 2–3 visual **Do / Avoid** pairs and light/dark contrast swatches.
- Add a lightweight **justification gate** to design reviews: any new illustration request must first answer *why plain typography, whitespace, or real product UI is not better*.

### Phase 2: Replace High-Traffic Product Surfaces (Scene Tier)
1. **First-run onboarding (first):** Replace the 3D isometric clay figurines with unified Scene-tier (~160–320px) object-led (or grounded-figure) illustrations built to the new spec.
2. **Table empty states (second):** Audit all empty states—remove illustrations from compact or high-density sub-tables, and migrate full-width table empty states from 1px B&W ink to the unified Scene-tier stroke weight, palette, and dark-mode tokens.
3. **Commission discipline (if using freelancers):** Run new assets through four sequential sign-offs—**(1) 2–3 rough concept thumbnails → (2) composition/value rough → (3) color rough → (4) final SVG/sRGB files**—and confirm commercial terms up front (media/channels, territory, duration, exclusivity, revision rounds, kill fee, and illustrator copyright/portfolio retention; standard workflow fields to confirm, not legal advice).

### Phase 3: Harmonize the Editorial Boundary (Hero Tier)
- **Blog article headers (last):** Keep the two-color woodcut print craft as an intentional editorial boundary so the blog retains a distinct voice without fighting the app.
- Align headers by locking them to Harborline's **shared role-based palette**, enforcing **quiet-zone and multi-ratio crop rules** (article header + social/feed thumbnail), and applying the **no-first-thought-noun** metaphor filter to future briefs.
