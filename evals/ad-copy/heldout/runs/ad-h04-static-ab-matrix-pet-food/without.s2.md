## Lead Static Concept — Control A

**Idea (one sentence):** Put the actual topper, the single-protein beef or turkey choice, the Omaha small-batch origin, and both prices right on the card—no borrowed proof, no vague pet-food claims.

*Assumed reader:* Cold Instagram/Facebook dog owners who already feed a base meal and do not know Marrow & Oat yet.

### Paired Text (Control A)

**On-Image Text (4 fixed slots, top-to-bottom):**
- **Slot 4 (Eyebrow / Meta):** `Marrow & Oat · Small batches, Omaha` *(35 chars, 6 words)*
- **Slot 1 (Headline):** `Single-protein dog food topper.` *(31 chars, 4 words)*
- **Slot 2 (Subhead):** `Freeze-dried beef or turkey · 12 oz pouch` *(41 chars, 7 words)*
- **Slot 3 (Price Line):** `$28 single bag · $24/mo delivery` *(32 chars, 5 words)*

**Feed Primary Text (Caption):**
> Made in small batches in Omaha, Marrow & Oat tops your dog’s bowl with single-protein freeze-dried beef or turkey.
>
> We launched last month, so we don’t have vet endorsements or review counts yet—just two options in 12 oz pouches: beef or turkey.
>
> $28 for a single bag, or $24 per delivery on monthly delivery ($4 less per bag). [Shipping & monthly cancel/pause terms]

*First sentence check:* 114 chars (19 words)—lands completely before Meta’s ~125-char mobile fold and continues the headline rather than repeating it.

**Feed Headline:** `Beef or Turkey Dog Topper (12 oz)` *(33 chars, 7 words)*  
**Link Description (FB placements where shown):** `$28 single · $24 monthly delivery` *(33 chars, 5 words)*  
**CTA Button:** `Shop Now`

---

## Visual Direction for the Designer

### Hierarchy & Visual Rules
Rank every element in 4 deliberate steps (no box borders around text, no drop shadows, no gradient scrims, no floating icons, no glass blur):
1. **Primary:** Slot 1 Headline (`Single-protein dog food topper.`) — largest size and heaviest weight, left-aligned.
2. **Secondary:** Product photograph (pouches + actual dry topper pieces) + Slot 2 Subhead.
3. **Tertiary:** Slot 3 Price Line — clearly legible on mobile without shouting louder than the headline.
4. **Meta:** Slot 4 Eyebrow (`Marrow & Oat · Small batches, Omaha`).

- **Surface & Contrast:** Place all text in a **flat, solid warm bone/cream top band** (e.g., `#F6F2EA`) with dark charcoal-ink type (e.g., `#1F1D1A`)—never overlay text directly onto the food photo. Keep one shared left margin edge across all four text slots.
- **Keep off the canvas:** No star icons, no "NEW!" starburst badges, no paw-print clip art, no fake review widgets, no "vet approved" seals, no "100% pure / no fillers / grain-free / grass-fed" icons (none of those claims were confirmed), and no scarcity labels like "limited stock."

### Recompose Across Ratios (Do Not Crop)
All horizontal and vertical bands sum cleanly to each canvas width/height. Use `72 px` outer margins on 4:5 (`72 + 936 + 72 = 1080 px` text column).

| Format | Dimensions | Top Band / Safe Area | Copy Band (Slot 4 → 1 → 2 → 3) | Gutter | Photo Band | Bottom Safe Area |
|---|---|---|---|---|---|---|
| **IG/FB Feed (Primary)** | `1080 × 1350` (4:5) | `72 px` | `392 px` (`32` + `24` + `160` [2×80 lh] + `24` + `88` [2×44 lh] + `24` + `40`) | `32 px` | `854 px` (full-bleed) | `0 px` |
| **Square Feed / Carousel** | `1080 × 1080` (1:1) | `64 px` | `344 px` (`28` + `16` + `144` [2×72 lh] + `16` + `76` [2×38 lh] + `20` + `44`) | `24 px` | `648 px` (full-bleed) | `0 px` |
| **Stories / Reels Static** | `1080 × 1920` (9:16) | `270 px` (empty `#F6F2EA`, ~14% UI-clear) | `420 px` (`32` + `24` + `176` [2×88 lh] + `24` + `96` [2×48 lh] + `28` + `40`) | `40 px` | `820 px` (full-bleed) | `370 px` (empty surface extension, ~19% UI-clear) |

- **Type sizing check (4:5 mobile scale ~0.35×):** Headline `~72 px` (`~25 pt` rendered), Subhead `~34 px` (`~12 pt`), Price `~32 px` (`~11 pt`), Eyebrow `~26 px` (`~9 pt`). Reserve the full `160 px` two-line box for Slot 1 so Control A and Variant B1 swap in place without shifting anything else.
- **Line wrap check (4:5, `936 px` column):** Slot 1 wraps cleanly to 2 balanced lines; Slot 2 fits comfortably on 1 line (with 2-line room built in as a worst case).

### Photography Direction (Control A — Studio Packshot)
- **Composition:** Clean 3/4 overhead studio shot on matte neutral stoneware or unglazed warm gray stone matching the calm top band. Place **both** 12 oz pouches (Beef slightly forward, Turkey beside/just behind) so the visual matches `beef or turkey` verbatim. Keep a small, honest pile of loose freeze-dried topper pieces beside the Beef pouch so buyers can see real texture and piece size.
- **Lighting:** Soft directional daylight from one side (single consistent shadow direction across pouch and pieces). No wet gloss, no fake steam, no hyper-saturated red meat color grading.
- **Pouch legibility:** Front labels crisp, flat, unobstructed; confirm actual ingredient/net-wt print reads true to the shipped 12 oz bag.

---

## Controlled A/B Test Matrix (3 Follow-Up Variations vs. Control A)

Each variation changes **exactly one variable** relative to Control A. Hold the feed primary text, feed headline, link description, CTA button, typography, colors, margins, slot coordinates, audience, placement, and landing page **100% identical** in every comparison.

| Test / Variant | Single Change vs. Control A | Held Identical | What Is Actually Isolated | Hypothesis | Primary Metric | Secondary / Guardrail Metrics |
|---|---|---|---|---|---|---|
| **Test 1 — Variant B (Candor Hook)** | **Slot 1 Headline only:** `Single-protein dog food topper.` → `No vet endorsements or reviews yet.` *(35 chars, 6 words; fits the same `160 px` 2-line box)* | Studio packshot, Slots 2–4, pixel coordinates, caption, feed headline, link description, CTA | **Leading with radical candor (zero-proof disclosure)** vs. **leading with the product spec (`single-protein`)** on the image | Because pet-food feeds are full of polished claims, we believe stating `No vet endorsements or reviews yet.` upfront stops cold scrollers more honestly and lifts qualified clicks/conversion vs. a standard spec headline. | **Cost per Purchase / Purchase CVR** *(readout alongside unique Link CTR)* | Outbound Link CTR, thumbstop/engagement, Landing Page bounce rate, negative ad comments/hides |
| **Test 2 — Variant C (In-Use Visual)** | **Photograph only:** Studio packshot (pouches + loose pile) → **In-use bowl shot:** hand sprinkling freeze-dried topper pieces onto base kibble in a plain ceramic bowl, with the Beef pouch open behind the bowl and the Turkey pouch beside it slightly soft *(same light direction and calm background value)* | Slots 1–4 text, font sizes, `#F6F2EA` top band, copy-to-photo split, caption, feed headline, link description, CTA | **In-use bowl demonstration** vs. **studio packshot + loose texture**—showing *how the topper fits an existing meal* vs. *what the bag looks like* | Because a freeze-dried topper sits on top of food the buyer already owns, we believe showing it hitting a real bowl clarifies the use case faster and increases purchase conversion vs. a standing pouch shot. | **Purchase CVR / Cost per Purchase** | Outbound Link CTR, CPC, Add-to-Cart rate, scroll-past / hide rate |
| **Test 3 — Variant D (Price on Image)** | **Slot 3 only:** Remove `$28 single bag · $24/mo delivery` from the image canvas—leave that `40 px` row as **blank `#F6F2EA` space** *(do not enlarge the photo or shift Slots 1, 2, or 4)* | Headline, subhead, eyebrow, studio packshot, photo crop, caption *(price stays inside the caption)*, feed headline, link description, CTA | **Price presence directly on the image** vs. **price deferred to the feed caption**—testing upfront price filtering vs. keeping visual focus uncluttered | Because $28/$24 filters price-sensitive clicks before the tap, we believe keeping price on Control A’s image produces lower CTR **but** higher Landing Page CVR and lower Cost per Purchase than Variant D. | **Cost per Purchase / Purchase ROAS** *(never call on CTR alone)* | Outbound Link CTR, CPC, Add-to-Cart rate, Landing Page bounce rate (expect higher bounce on D if unqualified clickers tap through) |

**Strict isolation check (why none of these drift):**
- In **Variant B**, the pouch stays identical and Slot 2 still reads `Freeze-dried beef or turkey · 12 oz pouch`, so category and flavor stay visible—only the *opening claim* changes (though note honestly that Slot 1 shifts off the words `single-protein`, leaving it in the caption and pouch).
- In **Variant C**, keep **both** pouches visible behind the bowl so the photo never contradicts `beef or turkey`.
- In **Variant D**, **never** re-center or scale up the photo when removing Slot 3, or you confound "no price" with "bigger photo/different framing."

---

## How to Run the Tests Cleanly

- **Use Meta’s A/B Test / Experiments split—not 4 ads in one ad set.** Dropping all four ads into a single ad set lets Meta shift spend unevenly toward early clicks, which is optimization, not a controlled test.
- **Test sequentially as A vs. B pairs** on a launch budget (recommended order: **A vs. C** or **A vs. D** first for the biggest signal, then **A vs. B**; re-test the surviving winner against the next challenger). Running all 4 arms simultaneously roughly doubles required sample size (and needs multiple-comparison adjustment).
- **Pre-commit sample size and duration (illustrative, two-sided α = 0.05, 80% power):**
  - *For a click-rate check* (1% baseline CTR): **~7,750 impressions/arm** to detect a 50% relative lift (1.0% → 1.5%), or **~42,700 impressions/arm** for a 20% relative lift (1.0% → 1.2%).
  - *For a purchase-CVR check* (3% baseline click-to-purchase): **~2,517 clicks/arm** to detect a 50% relative lift (3.0% → 4.5%), or **~13,914 clicks/arm** for a 20% relative lift (3.0% → 3.6%). At early launch volume, realistic tests often need to target **larger effects** or combine **qualitative/directional reads** with patience instead of calling winners early.
- **Minimum runtime:** At least **7 full days** to capture weekday vs. weekend behavior; do not peek and stop early. If a test ends inconclusive, report the confidence interval and plan the next test rather than extending a fixed-horizon run until it turns significant.
- **Landing-page thread:** Confirm the product page immediately repeats the ad’s exact facts (single-protein beef or turkey, small batches in Omaha, 12 oz pouch, `$28 single` / `$24 monthly`, full ingredient list, and terms) with zero surprise upsells or placeholder review widgets.

---

## Owner Confirmations Needed Before Launch

1. **Terms placeholder:** Replace `[Shipping & monthly cancel/pause terms]` with your real shipping cost/threshold and exact monthly-delivery pause/cancel rules.
2. **Prep & ingredients:** Confirm whether the topper is sprinkled dry or rehydrated (before shooting **Variant C**) and verify the full ingredient panel (especially how oats fit into `Marrow & Oat` alongside `single-protein beef or turkey`, so ad claims and the product page stay fully aligned; have any future nutrition/health claims reviewed before running).
3. **Freshness/retirement triggers:** Update `"We launched last month"` after 30 days (use the actual launch month/year), and retire **Variant B** plus that caption sentence the moment you collect real reviews or vet endorsements.
