### Executive Summary

Harborline HR does not currently have an illustration library—it has **five unrelated visual dialects** spanning 3D renders, 1px hand-drawn line art, Corporate Memphis vectors, glossy stock clip art, and editorial printmaking. Every dimension conflicts: dimensionality, line weight, color palette, metaphor, and production format.

For a B2B HR platform—where buyers evaluate trustworthiness, accuracy, and steadiness—the biggest risk isn’t just visual inconsistency; it’s **tone sabotage at high-stakes moments** (billing errors, pricing evaluation, and first-run onboarding).

---

### Worst-First Audit & Ranking

| Rank | Surface | Current Style | Severity | Primary Failure |
| :--- | :--- | :--- | :--- | :--- |
| **1 (Worst)** | **Billing error banners** | Glossy gradient stock cartoon robot with wrench | **Critical** | Tone-deaf trivialization during a high-anxiety, money-critical failure; adds visual noise where users need fast resolution. |
| **2** | **Pricing page cards** | Flat vector purple rubber-limbed people with coins & rockets | **High** | Generic, dated "Corporate Memphis" aesthetic undermines B2B credibility and clutters a high-intent conversion surface. |
| **3** | **First-run onboarding** | Glossy 3D isometric clay figurines on pastel pedestals | **High** | Toy-like first product impression; severe visual whiplash into empty states; expensive, heavy raster assets that resist iteration and dark mode. |
| **4** | **Empty states in table views** | Thin 1px B&W hand-drawn ink sketches | **Medium** | Right instinct (quiet restraint), wrong execution: 1px strokes break down on standard-DPI screens, lack contrast/dark-mode resilience, and clash with onboarding. |
| **5 (Least urgent)** | **Blog article headers** | Heavy two-color woodcut print textures | **Low–Medium** | Disconnected from product UI and hard to systematize, but lives on an editorial surface where expressive craft is tolerable and task friction is low. |

#### Detailed Findings

1. **Billing Error Banners — Cartoon Robot with Wrench (Critical)**
   - **Emotional mismatch:** In HR/payroll software, billing errors trigger immediate anxiety (locked seats, failed payroll runs, compliance risk). A glossy stock robot holding a wrench reads as flippant and signals low-trust software.
   - **UX friction:** Inline error banners require immediate scannability (what failed, impact, fix CTA). Decorative illustration steals space and weakens hierarchy.
   - **Fix insight:** This surface should not have an illustration at all.

2. **Pricing Page Cards — Purple Rubber-Limbed People + Coins & Rockets (High)**
   - **Commercial damage:** Pricing is evaluated by HR leaders, finance, and procurement. Cliché SaaS metaphors (giant coins, rockets) and exaggerated rubber-limbed figures feel dated and generic—directly fighting the calm, reliable positioning implied by *Harborline*.
   - **Clutter & palette drift:** Introduces an arbitrary purple palette and decorative noise onto cards whose only job is clear tier comparison.

3. **First-Run Onboarding — Glossy 3D Isometric Clay Figurines (High)**
   - **First-impression whiplash:** New customers move straight from playful, pastel 3D figurines into stark 1px black-and-white ink sketches in empty tables—making the product feel bolted together from different vendors.
   - **Maintenance trap:** Custom 3D renders are slow to update when onboarding flows change, ship as heavy rasters, and fail to adapt cleanly to theming or dark mode.

4. **Table Empty States — 1px B&W Hand-Drawn Ink Sketches (Medium)**
   - **Technical fragility:** Hairline 1px hand-drawn strokes look faint or pixelated on non-Retina displays, struggle with WCAG non-text contrast, and look spindly next to crisp UI typography.
   - **What to keep:** The **low-chroma, quiet energy** is actually the closest thing Harborline has to the right in-app tone. Empty tables should recede so the primary action (e.g., *Add employee*, *Import CSV*) leads.

5. **Blog Article Headers — Heavy Two-Color Woodcut Textures (Low–Medium)**
   - **Brand disconnect:** Unlike the robot or Corporate Memphis, woodcut textures have genuine editorial character—they just share zero DNA (palette, geometry, or motif) with the product.
   - **Operational drag:** Heavy textured artwork is hard to template for weekly content publishing and often muddies when scaled down to social cards or thumbnails.

---

### Prioritized Unification Plan

#### Target Architecture: One System, Three Tiers
Unifying does **not** mean forcing one identical drawing style onto every surface. It means establishing **one shared visual DNA**—clean, geometric SVG artwork with consistent stroke weight (1.5px–2px), tokenized brand neutrals + 1–2 restrained accents, and **object/workflow metaphors** (records, timelines, org charts, simplified UI motifs) instead of cartoon mascots—applied across three tiers:

- **Tier 0 — No Illustration (Semantic Icons Only):** Error banners, billing alerts, confirmations, dense pricing tables.
- **Tier 1 — Product Spots (Quiet & Functional):** Empty states, onboarding steps, zero-data views. Small, low-chroma SVGs mapped to CSS design tokens (auto-supporting light/dark mode).
- **Tier 2 — Editorial & Marketing (Expressive, Same DNA):** Blog headers and hero banners. Uses the exact same brand palette, geometry, and conceptual language as Tier 1, with permission for richer composition or subtle texture.

---

#### Phased Rollout

##### Phase 1: Immediate Triage — Stop the Bleeding (Week 1)
*Goal: Remove the two most damaging surfaces with zero custom illustration work.*
1. **Billing error banners:** Delete the cartoon robot. Replace with a crisp system status icon (`alert-circle` or `credit-card-off`), direct error copy, and a primary recovery button.
2. **Pricing page cards:** Strip the purple Corporate Memphis people, coins, and rockets. Replace with clean typographic hierarchy, structured tier badges, and lightweight 20–24px product icons (or subtle, real UI micro-previews).
3. **Art freeze:** Add a lightweight design-review rule blocking any net-new stock illustrations, 3D renders, or off-palette vectors.

##### Phase 2: Define the System & Starter Kit (Weeks 2–3)
*Goal: Build a small, durable foundation before redrawing anything.*
1. **Write a 1-page Illustration Spec:**
   - Canvas sizes (e.g., `80×80` mini-spot, `160×120` product spot, `1200×630` editorial).
   - Stroke & geometry rules (e.g., `1.5px–2px` uniform stroke, consistent corner radii—no 1px hairlines, no glossy gradients, no rubber-limb anatomy).
   - Color tokens: bind strokes and fills to semantic CSS variables (`--illus-stroke`, `--illus-surface`, `--illus-accent`) so light/dark mode works automatically.
   - Explicit **"When NOT to Illustrate"** list (banners, toasts, destructive confirmations, dense data tables).
2. **Ship a Starter Kit (8–12 reusable SVGs):** Cover universal HR concepts (people/team, documents/contracts, payroll/ledger, calendar/time-off, search/no-results, permissions/security, onboarding checklist) as versioned UI components—not loose PNG exports.

##### Phase 3: Unify Core In-App Product Surfaces (Weeks 3–5)
*Goal: Eliminate the onboarding-to-empty-state whiplash.*
1. **First-run onboarding:** Replace the glossy 3D clay figurines with Tier 1 SVGs—or better, **simplified schematic UI previews** built in the new line/token style that actually teach the user what they are setting up.
2. **Table empty states:** Replace the 1px B&W ink sketches with the new Tier 1 Starter Kit components. Keep the restrained, quiet mood, but gain crisp rendering at 1x/2x DPI, WCAG-safe contrast, and dark-mode parity.

##### Phase 4: Bridge Editorial & Marketing (Weeks 6–8)
*Goal: Bring the blog into the same brand family without killing its personality.*
1. **Evolve the blog headers into Tier 2:** Either retire the heavy woodcuts in favor of compositional Tier 2 illustrations built from the same geometric/palette system, or retain a **lighter, controlled print-grain accent** strictly constrained to Harborline's brand palette and shapes.
2. **Template for scale:** Build a modular Figma header template (backgrounds, grid, reusable visual motifs) so marketing can publish new posts in minutes without ad-hoc stock art.
3. **Skip full backfill:** Apply the new style to all net-new posts and refresh only the **top 10–15 highest-traffic evergreen articles**.

##### Phase 5: Governance (Ongoing)
*Goal: Keep the library from fragmenting again in 6 months.*
- **Single source of truth:** Distribute illustrations exclusively through the component library (`<Illustration name="empty-payroll" />`), never via ad-hoc image uploads.
- **Clear ownership:** Assign one owner (Design Systems or Brand Design) to review net-new illustrations against the 1-page spec.
- **Quarterly surface audit:** Run a 30-minute check each quarter for stray stock art introduced by new features or marketing campaigns.
