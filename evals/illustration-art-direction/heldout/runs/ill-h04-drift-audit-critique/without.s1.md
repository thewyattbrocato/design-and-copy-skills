### Executive Diagnosis

Harborline HR doesn’t just have a visual inconsistency problem—it has **five unrelated art directions colliding across trust-critical surfaces**, with no shared rules for *when* to illustrate versus stay quiet. For B2B HR software, where buyers evaluate operational maturity and employees interact with sensitive payroll and org data, this kind of patchwork reads as a stitched-together product.

---

### Audit: Problems Ranked Worst-First

| Rank | Surface | Current Artwork | Severity | Why It Ranks Here |
| :--- | :--- | :--- | :--- | :--- |
| **1 (Worst)** | **Billing error banners** | Glossy gradient stock cartoon robot with a wrench | **Critical** | **Trust and tone mismatch on a high-anxiety surface.** A cutesy stock mascot trivializes a payment failure or service risk, signals a cheap template, and wastes vertical banner space. Error banners should not have character illustrations at all. |
| **2** | **Pricing page cards** | Flat purple rubber-limbed people with giant coins and rockets | **High** | **Revenue-surface credibility drain.** "Corporate Memphis" tropes (rubber limbs, rockets, coins) are the most fatigued cliché in SaaS. They make Harborline look interchangeable with generic startups and add visual noise to a comparison table where buyers need fast scannability. |
| **3** | **First-run onboarding** | Glossy 3D isometric clay figurines on pastel pedestals | **High** | **Jarring first in-product impression + highest maintenance debt.** The toy-like 3D clay look clashes violently with flat UI and feels infantilizing for HR admins. Worse, 3D renders are slow and expensive to extend for new flows, heavy to load, and don’t adapt cleanly to theming or dark mode. |
| **4** | **Table empty states** | Thin 1px B&W hand-drawn ink sketches | **Medium** | **Right temperament, wrong execution.** Quiet, low-chroma art is appropriate for utility views, but 1px strokes break down on non-Retina displays, read as unfinished wireframes next to polished UI, and have zero visual tie to the brand palette or geometry. |
| **5 (Least urgent)** | **Blog article headers** | Heavy two-color woodcut print textures | **Low** | **Isolated, but the only ownable style you have.** Top-of-funnel editorial carries the lowest operational risk, and two-color printmaking actually has craft and distinctiveness. The issue isn’t that it’s bad—it’s that it’s completely unbridged to the product UI and too dense to scale down to small surfaces. |

---

### Practical, Prioritized Unification Plan

Don’t force one dense illustration style onto every surface. Build **one visual system with three expressiveness tiers**—including an explicit rule for where illustrations are banned—and roll it out in order of risk and speed-to-fix.

#### Step 1: Define the Target System (One DNA, Three Tiers)

Anchor the system in the **editorial credibility and two-color discipline** already working on the blog, translated into clean, scalable vector geometry for product UI:
- **Shared Visual DNA:** Consistent 2px optical stroke in brand ink/navy, crisp geometric-meets-editorial forms, flat fills limited to 1–2 muted brand accent tokens, and SVG-first assets driven by CSS custom properties (`--illus-ink`, `--illus-surface`, `--illus-accent`).
- **Metaphor Rules:** Illustrate concrete HR moments and objects (org structures, schedules, documents, people rendered with restrained proportions). Explicitly ban rockets, giant coins, robots, and rubber-limbed characters.

Map every surface to a tier:
- **Tier 0 — No Illustration (Alerts, billing errors, destructive states):** Semantic icon + clear copy + direct CTA only.
- **Tier 1 — Product Spot Illustrations (Empty states, onboarding, confirmations):** Compact (80–160px), lightweight SVGs, uniform 2px stroke, neutral ink + 1 brand accent fill, zero heavy texture.
- **Tier 2 — Marketing & Editorial (Blog headers, launch heroes):** Same drawing grammar, proportions, and two-color token palette as Tier 1, unlocked for larger compositions and subtle woodcut/print texture so marketing feels like the expressive sibling of the app.

---

#### Step 2: Execute in Four Prioritized Phases

**Phase 0 — Stop the Bleed (Week 1 | Zero new art required)**
1. **Billing error banners (#1):** Delete the cartoon robot. Replace with a standard semantic status icon, clear error explanation, and a direct recovery CTA (e.g., *Update payment method*).
2. **Pricing page cards (#2):** Strip out the purple rubber-limbed illustrations. Replace with clean typography, plan badges, or crisp 24–32px product icons. B2B pricing tables almost always scan and convert better without card illustrations; only revisit if conversion testing shows a need.

**Phase 1 — System Spec & Starter Kit (Weeks 2–3)**
1. Publish a concise **Illustration Spec** in Figma/docs covering: the Tier 0/1/2 decision matrix, canonical artboard sizes, stroke/corner rules, semantic color tokens, and the banned-metaphor list.
2. Build a **starter library of 6–8 reusable Tier 1 SVGs** (optimized via SVGO, token-bound, tested at 1x and 2x DPI) to validate the style in real product screens before scaling production.

**Phase 2 — High-Visibility Product Unification (Weeks 4–6)**
1. **First-run onboarding (#3):** Replace the 3D clay scenes with 3–4 Tier 1/1.5 vector scenes from the new system. This eliminates the sharpest in-app clash, cuts page weight, and makes future onboarding iterations fast to produce in-house.
2. **Table empty states (#4):** Upgrade the 1px ink sketches to standardized Tier 1 spot illustrations (2px stroke, subtle brand-tinted backdrop shape, paired with an action button). Prioritize the top 5 most-visited tables first, then batch-migrate the long tail.

**Phase 3 — Editorial Bridge & Governance (Weeks 7–8+)**
1. **Blog headers (#5):** Keep the two-color woodcut identity, but formalize it as **Tier 2**—align its colors to the brand tokens and standardize line density so it clearly belongs to the same family as Tier 1 product spots. Apply to new posts going forward and backfill only top-traffic evergreen articles.
2. **Prevent drift:**
   - **Single source of truth:** Ship illustrations from one versioned SVG package/Figma library; ban ad-hoc stock downloads in PRs.
   - **Lightweight design gate:** Every new illustration request must declare its Tier (0/1/2), use semantic tokens, and pass a quick check (*Does this surface actually need an illustration?*).
   - **Clear ownership:** Assign one designer as system owner to maintain the spec and brief any external illustrators against it.
