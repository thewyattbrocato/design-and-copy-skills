## 1. Lead Static Concept (Control — C)

**Angle:** Show how the topper fits into a meal the buyer already serves, with no invented proof or hype.

### Paired Text

| Slot | Copy | Count |
| --- | --- | --- |
| **On-image headline** | `One protein over your dog's everyday kibble.` | 7 words · 44 chars |
| **On-image subhead** | `Freeze-dried beef or turkey · 12 oz · Made in Omaha` | 51 chars |
| **On-image price line** | *(None on Control — isolated in V3)* | — |
| **Feed headline** | `Dog Food Topper · $28 ($24/mo)` | 30 chars |
| **Feed description** *(FB)* | `Single-protein beef or turkey, 12 oz.` | 37 chars |
| **CTA button** | `Shop Now` | — |

**Feed primary text (caption):**
> Sprinkle one protein over the kibble your dog already eats.
>
> Marrow & Oat makes freeze-dried dog food toppers in small batches in Omaha. Choose single-protein beef or turkey, in 12 oz pouches. We launched last month and have no reviews or vet endorsements to quote.
>
> $28 single 12 oz pouch, or $24/month on monthly delivery ($288/yr if kept 12 months; $4 less per bag, 14% less). [add: shipping cost, cancel/skip terms, and refund policy]

*(First line is 59 characters so it lands whole before the mobile truncation fold. Keep your landing page repeating the same "everyday kibble" promise and exact $28 / $24 terms.)*

### Visual Direction for the Designer

- **Formats (recompose, do not crop):**
  - **Primary — 4:5 portrait (1080 × 1350 px)** for maximum vertical feed presence on IG/FB.
  - **Secondary — 1:1 square (1080 × 1080 px)** rebuilt from scratch (tighter vertical stack or bowl beside pouches) so neither the pouch tops nor text margins clip.
  - **If adapted to 9:16 Stories later:** recompose and leave the top and bottom **12–15%** clear for platform UI overlays.
- **Grid & alignment (4:5):** Use **72 px outer margins** on all sides (active text column: **936 px**; 24 px base unit). Align headline and subhead **flush left at x = 72 px** — do not center the headline over left-aligned copy. Leave at least **48 px** of clear room between the text band and the top of the pouches.
- **Visual hierarchy (4 ranked tiers):**
  1. **Primary:** The headline + the half-and-half dog bowl moment (squint test: only these two register first).
  2. **Secondary:** Both standing **12 oz pouches** (Beef in front, Turkey slightly behind so both flavors match the subhead; keep whole pouches uncropped) + the subhead at roughly **40–50%** of the headline size and a lighter weight step.
  3. **Tertiary:** A small `Marrow & Oat` wordmark at the bottom-left safe edge (only if the pouch labels lose legibility at ~375 px mobile feed width).
  4. **Texture / meta:** Plain matte countertop surface and natural daylight.
- **Shot & lighting:** 45°–60° elevated angle looking into a plain ceramic dog bowl — **half bare dry kibble, half topped with freeze-dried beef pieces** — with an owner's hand sprinkling a small pinch above the topped half. Both pouches stand behind in sharp-enough focus to read flavor labels. Natural window daylight, real kitchen surface (warm stone, pale plaster, or light wood). No dog face in frame on Control so later tests don't confound "dog face" with composition.
- **Text zone & contrast:** Compose the upper **~28–30% (~380–400 px)** as a clean, uncluttered wall/backdrop — or add a subtle solid band / directional scrim behind the text. Check contrast against the **lightest and darkest pixels** beneath the copy (target **≥ 4.5:1** for the subhead, **≥ 3:1** for the large headline).
- **Color & restraint:** Neutral off-white/stone backdrop and deep charcoal ink (or match existing Marrow & Oat brand type/palette). Let the meat, kibble, and pouches supply color. **Keep out:** star ratings, checkmarks, "vet-recommended" / "#1" / "best-selling" seals, press logos, sale starbursts, countdowns, drop-shadow stickers, or "grain-free" / "grass-fed" claims not confirmed by the ingredient panel.

---

## 2. Controlled A/B Test Matrix (3 Follow-Up Variations)

Each variation changes **one single element** against Control so a lift or drop can be attributed cleanly. Do not bundle changes across arms.

| Variant | Isolated Variable (Exact Change) | Held Constant | Hypothesis | Primary Metric | Secondary / Diagnostic | Guardrail |
| --- | --- | --- | --- | --- | --- | --- |
| **V1: Candor Hook** | **On-image headline only.** Replace `One protein over your dog's everyday kibble.` (7 words, 44 chars) with **`No vet endorsements. No reviews. Just one protein.`** (8 words, 50 chars). | Same photo, font, size, line-wrap box, subhead, no price line, feed caption, feed headline, CTA, audience, landing page. | Because skeptical dog owners are fatigued by badge-heavy pet-food ads, we believe leading directly with our honest zero-proof stance will earn higher-intent engagement and more purchases than the everyday-kibble hook for cold dog-owner audiences. | **Purchase CVR per landing-page view** *(or Add-to-Cart rate if underpowered early)* | Outbound link CTR, cost per landing-page view, post saves/comments | Negative feedback / ad hide rate, CPM, CPA |
| **V2: Visual Framing** | **Photograph / composition only.** Replace the 45°–60° bowl-pour scene (kibble + hand + pouches) with an **overhead flat-lay** of both **12 oz pouches** beside a neat measured pile of freeze-dried pieces — no bowl, no kibble, no hand. | Same headline, subhead, top text-band color/luminance & box size, no price line, feed caption, feed headline, CTA, audience, landing page. | Because seeing the literal pouch and freeze-dried texture removes guesswork faster than a lifestyle pour, we believe a clean product flat-lay will lift click-to-purchase rate for cold shoppers scanning quickly on mobile. | **Purchase CVR per landing-page view** *(same rule as V1)* | Outbound link CTR, product-page scroll depth, thumbstop/view-through if tracked | CPM, bounce rate on landing page, CPA |
| **V3: On-Image Price** | **On-image price line only.** Add one quiet tertiary line flush-left at the bottom safe edge (y ≈ 1245–1278 px, smaller than subhead, no starburst/badge): **`$28 single · $24/mo delivery (12 oz)`** (36 chars). | Same photo, headline, subhead, top text band, feed caption (already states $28 / $24), feed headline, CTA, audience, landing page. | Because shoppers who won't pay $24–$28 currently tap out of curiosity before opening the caption, we believe surfacing the price on the image will **lower CTR slightly** while raising click-to-purchase rate and lowering CPA for ready-to-buy dog owners. | **Cost per purchase (CPA)** and **purchase CVR per landing-page view** *(do not judge on CTR)* | Outbound link CTR, monthly delivery vs. single-bag checkout mix | CPM, checkout abandonment, early subscription cancels / refunds |

*(Designer guardrails: in **V1**, match the exact headline font size and width so line height doesn't shift. In **V2**, keep the top text-band background luminance identical to Control so you isolate composition rather than contrast. In **V3**, keep the price strip quiet — tertiary hierarchy — so you isolate price disclosure rather than "loud banner" effect.)*

### Running the Tests Cleanly

- **Run sequential 50/50 A/B rounds, not a 4-way launch split:** Testing 4 arms simultaneously roughly **doubles** the sample required for the same power and multiplies false-positive risk — and Meta's campaign-budget optimization will starve arms based on early CTR spikes. Use Meta's **A/B Test** tool (concurrent 50/50, equal spend) for:
  1. **Round 1:** `C vs. V1` (cheapest — text swap only; resolves the biggest cold-traffic unknown). Promote the winner as the new Control.
  2. **Round 2:** `Winner vs. V2` (re-base V2's headline to match Round 1's winner so only the image changes).
  3. **Round 3:** `Winner vs. V3` (re-base V3 to Round 2's winner so only the price line changes).
- **Pre-commit duration and sample size (don't peek and stop early):** Run every test at least **7 full days** to cover weekday vs. weekend patterns. At standard **95% confidence (two-sided α = 0.05), 80% power**, approximate per-variant sizes are:
  - *Downstream purchase CVR (3% baseline):* **~14,000 landing-page views/variant** to detect a 20% relative lift (3.0% → 3.6%), or **~2,500/variant** for a 50% lift (3.0% → 4.5%).
  - *Upstream link CTR (1% baseline):* **~43,000 impressions/variant** for a 20% lift (1.0% → 1.2%), or **~7,700/variant** for a 50% lift (1.0% → 1.5%).
  - If launch spend can't reach purchase-CVR sample in 2–4 weeks, read **upstream CTR + Add-to-Cart rate** as a directional creative signal — **never call an ad test "statistically proven" from a tiny sample**, and keep V3 judged on **CPA / purchases** (not CTR) so lower curiosity clicks aren't misread as a loss. Log the effect size and confidence interval, not just a winner/loser label.

---

**Before launch — 2 items to fill or verify:**
- **Missing owner inputs:** Supply real unedited photos of both 12 oz pouches and actual freeze-dried pieces, confirm the **full ingredient panel & feeding guide** (buyers will ask what besides beef/turkey is in *Marrow & Oat*), and replace `[add: shipping cost, cancel/skip terms, and refund policy]` with exact published terms.
- **Compliance check:** Auto-renewal subscription disclosures and pet-food label/product claims are regulated categories and rules vary by state — have the final ad copy, pouch text, and monthly delivery terms checked before publishing.
