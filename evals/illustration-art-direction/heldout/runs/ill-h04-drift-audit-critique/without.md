### Executive Summary

Harborline HR does not currently have an illustration library—it has **five unrelated asset styles** (3D clay, 1px indie ink, Corporate Memphis, legacy stock clip-art, and editorial woodcut) competing across the customer journey. For an HR platform—where buyers and admins trust you with payroll, compliance, and employee data—visual incoherence reads as operational immaturity.

The fix is **not** to redraw all five surfaces at once. Two of the worst offenders shouldn’t have illustrations at all and can be removed in Week 1, while the strongest traits of the remaining surfaces (the restraint of the empty states and the editorial craft of the blog) can anchor a single, scalable vector system.

---

### Audit: Problems Ranked Worst-First

| Rank | Severity | Surface & Current Style | Why It Hurts Harborline HR | Keep / Cut / Replace |
| :--- | :--- | :--- | :--- | :--- |
| **1** | **Critical** | **Billing error banners**<br>Glossy gradient stock cartoon robot holding a wrench | **Tone-deaf at peak anxiety.** Billing failures in HR software threaten payroll runs and seat access. A cheesy cartoon robot trivializes a financial/operational problem, destroys institutional trust, and clutters an alert banner that needs fast recovery action. | **Cut.** Replace with a semantic alert icon + clear recovery CTA. |
| **2** | **High** | **Pricing page cards**<br>Flat vector purple rubber-limbed people with giant coins & rockets | **Damages conversion and enterprise credibility.** Corporate Memphis clichés look dated (2019 startup template) and signal consumer fintech rather than reliable HR infrastructure. Busy floating graphics inside pricing cards also compete with plan-tier comparison. | **Cut** from cards. Use clean hierarchy and optional minimal tier badges. |
| **3** | **High** | **First-run onboarding**<br>Glossy 3D isometric clay figurines on pastel pedestals | **Creates immediate product whiplash & high maintenance debt.** Toy-like 3D clay sets an overly playful tone, then abruptly drops users into sparse 1px B&W tables. 3D renders are also slow/expensive to update when flows change, heavy in file size, and awkward on dark or tinted surfaces. | **Replace** with product-aligned vector scenes. |
| **4** | **Medium** | **Table empty states**<br>Thin 1px B&W hand-drawn ink sketches | **Right restraint, wrong execution.** Quiet, low-noise graphics are appropriate for data tables, but 1px hand-drawn strokes feel fragile/unfinished, break down on non-retina displays or small viewports, lack brand color tokens, and clash with every other surface. | **Replace** (keep the low-noise restraint, upgrade to tokenized vector spots). |
| **5** | **Low** | **Blog article headers**<br>Heavy two-color woodcut print textures | **High craft, zero shared DNA.** Editorial surfaces *should* be more expressive, and woodcut has real personality. The issue is isolation: its palette, heavy texture, and tone have no bridge to the product, so readers clicking from blog → pricing → app feel like they switched companies. | **Evolve** to share the unified brand palette and geometry. |

---

### Prioritized Unification Plan

#### Step 1: Establish the "Subtraction First" Rule (Surface-Tier Matrix)
Before creating new artwork, define where illustration is—and is not—allowed.

* **Tier 0 — No Illustration (Semantic UI Icon Only):** Billing/error banners, toasts, inline warnings, and dense pricing cards. Clarity beats decoration.
* **Tier 1 — Spot Illustrations (Table Empty States, Setup Prompts):** 64–120px clean vector SVGs. Minimal, scannable, never competing with the primary CTA.
* **Tier 2 — Scene Illustrations (First-Run Onboarding, Key Feature Heroes):** 200–320px vector compositions that blend brand warmth with abstracted Harborline UI motifs (rosters, timelines, paystubs) so onboarding visually previews the actual app.
* **Tier 3 — Editorial Headers (Blog, Reports, Guides):** Same brand palette and geometric discipline as Tiers 1–2, with permission to use higher contrast and restrained tactile print/grain texture (preserving the strongest quality of the current woodcut headers).

#### Step 2: Define One Shared Visual System
Create a concise, enforceable **Illustration Spec** so all tiers clearly belong to Harborline HR:

* **Style:** Clean, structured editorial vector. Consistent optical stroke weight (`1.5px` or `2px` on a defined artboard grid—never fragile `1px` hairlines), disciplined geometry, zero glossy gradients, zero 3D clay, and zero rubber-limbed characters.
* **Subject Matter:** Favor **abstracted UI + grounded workplace/system objects** (documents, calendars, org structures, subtle maritime/navigation cues if aligned with the Harborline brand) over full-body cartoon people. Object/UI metaphors age better, localize cleanly, and stay scannable in tables.
* **Tokenized Palette:** Limit in-product art (Tiers 1–2) to **neutral ink + surface tone + 1 primary brand accent + 1 muted secondary accent**, bound to CSS custom properties (`currentColor` / design tokens) so every SVG adapts automatically to light/dark themes and contrast checks.
* **Technical Standards:** Inline or componentized SVGs, SVGO-optimized (`< 5KB` for Tier 1 spots), `aria-hidden="true"` when decorative, with explicit viewBox and container sizing.

---

### Phased Rollout Schedule

| Phase | Timeline | Actions | Deliverable & Impact |
| :--- | :--- | :--- | :--- |
| **Phase 0: Triage** | **Week 1** | • Remove the cartoon robot from all billing/error banners; use standard semantic alert icons.<br>• Strip purple rubber-limbed vectors from pricing cards; tighten card typography and plan differentiation. | **Immediate trust win with zero new art.** Eliminates the #1 and #2 worst problems in days. |
| **Phase 1: System & Pilot** | **Weeks 2–3** | • Publish the 1-page Illustration Spec (grid, stroke, color tokens, do/don't examples, Tier 0–3 rules).<br>• Design a pilot kit: 4 core Tier 1 spots (empty table, no search results, restricted access, all caught up) + 2 Tier 2 onboarding scenes.<br>• QA in real app UI (1x/2x displays, dark mode, mobile). | Validated visual language and token pipeline before scaling production. |
| **Phase 2: Core Product** | **Weeks 4–6** | • Replace 3D clay figurines in **first-run onboarding** with Tier 2 vector scenes.<br>• Replace 1px ink sketches across **table empty states** with a reusable `<EmptyStateIllustration name="..." />` component backed by the Tier 1 library (consolidating near-duplicate states). | Seamless visual continuity from first-run onboarding straight into daily app workflows; lower asset payload. |
| **Phase 3: Editorial Alignment** | **Weeks 7–8** | • Update the **blog header** art direction and template to use the unified brand palette and cleaner vector structure while keeping its high-contrast editorial texture.<br>• Apply to all new posts; backfill **only the top 10–15 highest-traffic evergreen posts** rather than the full archive. | Cohesive brand bridge from top-of-funnel content into the product without burning budget on low-traffic archives. |
| **Phase 4: Governance** | **Ongoing** | • Maintain a single Figma library + versioned SVG component package.<br>• Block ad-hoc stock downloads or raw PNG illustrations in design/PR reviews.<br>• Require every new request to declare its Tier (0–3) and prove no existing Tier 1 metaphor covers the case before commissioning net-new art. | Prevents the library from splintering again as new squads ship features. |
