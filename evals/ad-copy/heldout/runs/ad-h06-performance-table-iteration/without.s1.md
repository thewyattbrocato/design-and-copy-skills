### 1. What the Data Actually Says

Across the 14 days, total spend is **$2,000** for **29 purchases** (**$4,205 gross revenue** at $145/coat; **$68.97 blended CPA**; **2.10× gross ROAS** before COGS, shipping, fees, and exchange costs).

| Variant | Spend (Share) | 3-Sec Hook | Link CTR | CPC | Purchases | CPA | Exact 95% CPA CI\* | Gross ROAS | Implied Clicks† | Implied CPM† | Implied CVR† | Click / 3-Sec View† |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **A** (Workshop wear-test) | $620 (31.0%) | 34% | 1.45% | $1.38 | 14 | $44.29 | $26–$81 | 3.27× | ~449 | ~$20.01 | ~3.12% | ~4.26% |
| **B** (Studio flat-lay) | $580 (29.0%) | 18% | 0.92% | $2.10 | 6 | $96.67 | $44–$263 | 1.50× | ~276 | ~$19.32 | ~2.17% | ~5.11% |
| **C** (Stitching/pocket macro) | $610 (30.5%) | 31% | 0.88%‡ | $1.95 | 5 | $122.00 | $52–$376 | 1.19× | ~313 | ~$17.16 | ~1.60% | ~2.84% |
| **D** (Founder 15s fit check) | $190 (9.5%) | 28% | 1.52% | $1.40 | 4 | $47.50 | $19–$174 | 3.05× | ~136 | ~$21.28 | ~2.95% | ~5.43% |

*\*Exact two-sided 95% Poisson confidence interval on purchase count, holding spend fixed (i.e., sampling uncertainty only — does not account for auction/targeting differences).*  
*†Back-calculated from rounded reported numbers (`clicks = spend / CPC`, `impressions = clicks / CTR`, `CVR = purchases / clicks`). Verify raw Ads Manager columns before reporting internally.*  
*‡Variant C reports `0.88% CTR`, not `link CTR` (see caution #4 below).*

**Three real takeaways:**
1. **Top-of-funnel attention and clicks separate the ads far more clearly than purchases do.** Both human-wearing-the-coat videos (**A** and **D**) outperform **B** and **C** by roughly **+0.53 to +0.64 percentage points on CTR** (~58–73% higher) and **$0.55–$0.72 cheaper CPC** (~$1.38–$1.40 vs. $1.95–$2.10). At similar implied CPMs (~$17–$21), that CTR gap is the cleanest signal in the dataset.
2. **Variant C proves hook rate ≠ buying intent.** C holds the scroll almost as well as A (**31% vs. 34%**, generating ~11,020 implied 3-sec views vs. A's ~10,535), yet loses ~40% of A's click rate (0.88% vs. 1.45%) and converts only ~2.8% of 3-sec viewers into clicks (vs. 4.3% for A, 5.1% for B, and 5.4% for D). Macro stitching/pocket shots earn visual curiosity; they don't explain who the coat is for, how it fits, or why to click.
3. **CPA and post-click CVR rankings are directional, not proven.** On exact two-sided Poisson rate tests (purchases per dollar spent), none of the individual pairwise comparisons reach α = 0.05 (**A vs. B:** 2.18×, *p* = 0.12; **A vs. C:** 2.75×, *p* = 0.064; **A vs. D:** 1.07×, *p* = 1.00). Post-hoc exploratory pooling of A against B+C combined gives 2.44× (*p* = 0.033), which supports treating A as the current benchmark — just don't confuse exploratory pooling with a pre-planned test win. Implied CVR differences (3.12% vs. 2.17% vs. 1.60%) are all within sampling noise (A vs. C: *p* = 0.19).

---

### 2. Be Careful Interpreting

- **Low purchase volume and wide CPA uncertainty:** 29 total purchases in 14 days (~14.5/week across all four ads combined) is below Meta's typical learning-phase rule of thumb (~50 optimization events/week/ad set). Every ad's 95% CPA interval overlaps A's ($26–$81). Don't assume $44.29 or $47.50 will hold as spend scales.
- **Variant D is under-sampled ($190 spend, 4 purchases):** Only 9.5% of budget went to D, so its $47.50 CPA (95% CI: $19–$174) is *unproven*, not "tied with A." Check *why* it only spent $190 — launched late, paused early, or starved by CBO/Advantage+ delivery?
- **Observational delivery, not a randomized split test:** Meta shifts delivery across different audiences, placements, frequencies, and times of day. Notice C had the lowest implied CPM (~$17.16) and D the highest (~$21.28) — high-scroll-stop aesthetic creative often gets routed to cheaper, lower-intent inventory.
- **Labeling mismatch on Variant C ("CTR" vs. "link CTR"):** Confirm in Ads Manager whether C's `0.88%` is `CTR (Link)` or `CTR (All)`. If it's `CTR (All)`, its true outbound link CTR is even lower than 0.88% (and if `CPC` is also All-clicks rather than Link, its implied CPM and CVR change).
- **Apples-to-oranges format & missing business metrics:**
  - If B is a static flat-lay (or lightly animated flat-lay) compared against live-action video, judging it on 3-sec hook rate isn't a clean comparison — its real strike in cold feed is the **0.92% link CTR / $2.10 CPC**.
  - **Missing unit economics:** Without COGS, shipping, payment fees, discounts, and **free-exchange cost/rate**, break-even CPA is unknown. $97–$122 is very likely unprofitable on a $145 coat, and even $44–$48 needs a margin check before scaling.
  - **Missing funnel/attribution context:** Confirm attribution window (e.g., 7-day click / 1-day view), cold prospecting vs. retargeting split, hold rate / average watch time (to see where viewers drop after second 3), add-to-cart rate, and which of the 3 colors/sizes convert or get exchanged.

---

### 3. Keep, Fund Further, or Pause

| Variant | Decision | Why & Next Action |
|---|---|---|
| **A** (Workshop wear-test) | **Keep as control** | Best blend of spend ($620), purchases (14), hook (34%), link CTR (1.45%), and CPC ($1.38). Leave the live ad unedited as your benchmark. |
| **D** (Founder 15s fit check) | **Keep & fund fairly** | Strong CTR (1.52%), CPC ($1.40), and hook-to-click ratio (~5.4%), but only $190 spent. Fund to ~$600+ comparable exposure before judging. |
| **B** (Studio flat-lay + badge) | **Pause in cold feed** | Lowest hook (18%), highest CPC ($2.10), $96.67 CPA across $580. Optional narrow reuse only later in warm retargeting or catalog/DPA, not prospecting. |
| **C** (Stitching & pocket macro) | **Pause standalone; reuse footage** | Worst CPA ($122.00) and CTR (0.88%) across $610. Keep the macro clips as **mid-video B-roll** inside a problem- or fit-led video (see Variant E). |

**Test setup tip:** Pausing B and C frees **$1,190 per 14 days** to fund D properly and test the three new variants below. To avoid another $190 starvation problem like D, run new variants with **equal/controlled budgets** (Meta Experiments A/B test or fixed per-ad-set budgets) rather than dumping them all into one CBO against A. Evaluate on **link CTR, hook rate, hold rate/ThruPlay, CPC (link), add-to-cart, and purchase CPA** against your real break-even CPA.

---

### 4. Three New Meta Feed Ad Variants

These are **test hypotheses**, not performance forecasts — I cannot predict what CPA or ROAS they will hit. Brackets mark facts you should fill in before launching (no specs, color names, fabric weights, or policy terms were invented).

#### Variant E — Problem-Led Wear Test + Macro Proof Insert
- **Data link & hypothesis:** Variant A won top-of-funnel attention (34% hook) and click intent (1.45% CTR); Variant C's macro shots stopped the scroll (31% hook) but failed to earn clicks (0.88% CTR) without context. **Hypothesis:** Opening with A's problem-in-motion and placing C's stitching/pocket macro *mid-video as proof* (seconds 4–10) keeps A's click intent while testing whether craft proof improves conversion efficiency once the viewer cares.
- **Format:** 20–25 sec 4:5 or 9:16 feed video, workshop setting, burned-in captions readable muted.
  - **0–3s (Hook):** Side-by-side or close-up in motion showing `[actual shop item, e.g., tape measure]` loaded into a pocket on a real wearer (no staged breakage). On-screen caption (72 chars): `Loaded pockets drag a thin jacket sideways. Watch how these pockets sit.`
  - **3–10s (Proof insert — C's footage):** Hard cut to Variant C's close-up stitching and pocket macro while the wearer moves/reaches. Caption: `[brief factual detail visible on camera, e.g., pocket stitching and construction]`.
  - **10–20s (Offer & wear check):** Pull back to full coat worn in the shop, quick flash of all 3 colors `[color 1 / color 2 / color 3]`. Caption: `Heavyweight canvas chore coat. $145. Free exchanges [terms].`
- **Primary text (opening line — 87 chars, fits before truncation):**
  > A chore coat only earns its spot by the door if loaded pockets stay put while you work.
  >
  > Kestrel Workwear's heavyweight canvas chore coat is built to be worn hard and loaded up. Watch the pocket and stitching close-ups after the wear test above.
  >
  > $145 · 3 colors (`[color 1 / color 2 / color 3]`) · Free exchanges `[window/condition, e.g., unworn within X days]`.
- **Headline (36 chars):** `Heavyweight canvas chore coat — $145`
- **Description (25 chars):** `3 colors. Free exchanges.`
- **CTA:** Shop Now
- **Single variable changed vs. A / metric to watch:** Adds C's macro proof insert at seconds 4–10 (same workshop problem-led structure). Watch **hold rate / ThruPlay, link CTR, and purchase/add-to-cart rate vs. A**.

#### Variant F — Founder Fit Check + Free-Exchange Risk Reversal
- **Data link & hypothesis:** Variant D posted the highest link CTR (1.52%) and strong hook-to-click efficiency (~5.4%) on limited spend ($190), suggesting shoppers buying a $145 outerwear piece online respond to seeing real fit. **Hypothesis:** Naming the sizing objection, the **$145 price**, and **free exchanges** up front tests whether pre-qualifying price and lowering size anxiety improves click-to-purchase conversion vs. D's base fit check (even if upfront price slightly trims raw CTR).
- **Format:** 15–20 sec talking-to-camera founder video, natural daylight, muted-readable captions.
  - **0–3s (Hook):** Founder already wearing the coat over a hoodie, facing camera. On-screen caption (93 chars): `Picking a $145 coat online? Here is how it fits over a hoodie—and what if you miss your size.`
  - **3–12s (Fit proof):** Text overlay `[founder height, weight, size worn]`. Founder zips/buttons or turns sideways, raises arms across chest, and steps back so sleeve/hem length are clear.
  - **12–18s (Offer & close):** Hold up the other two colors `[color 2 / color 3]`. Caption: `3 colors. $145. Free size exchanges [window/condition].`
- **Primary text (opening line — 112 chars, fits before truncation):**
  > Sizing guess holding you back on a $145 coat? Here is the fit over a hoodie, and exchanges are free if you miss.
  >
  > Shown here: size `[size]` on `[height / weight]` over `[base layer]`. That way you can judge sleeve length and shoulder room before you order.
  >
  > Heavyweight canvas chore coat — $145 in 3 colors (`[color 1 / color 2 / color 3]`). Free exchanges `[window/condition and shipping-label note]`.
- **Headline (31 chars):** `Free size exchanges | $145 coat`
- **Description (29 chars):** `3 colors. Heavyweight canvas.`
- **CTA:** Shop Now
- **Single variable changed vs. D / metric to watch:** Explicitly surfaces $145 price, hoodie layering, and free-exchange terms (vs. D's base 15s fit check). Watch **link CTR (expect possible filtering), add-to-cart rate, purchase rate per click, and exchange rate if tracked**.

#### Variant G — Three Colors Worn in Motion (Replaces Studio Flat-Lay)
- **Data link & hypothesis:** Variant B's studio flat-lay stalled at 18% hook rate and $2.10 CPC, while A and D both benefited from real people wearing the coat — yet neither A, C, nor D tested **color choice** or a **non-workshop everyday context**. **Hypothesis:** Showing all 3 colors on moving people in the first 3 seconds tests whether visual choice + broader wear context beats flat-lay creative and opens reach beyond workshop-only buyers.
- **Format:** 15 sec rapid-cut or 3-panel split-screen 4:5 video, natural outdoor/street light (no studio flat-lay, no pasted "Shop Now" badge).
  - **0–3s (Hook):** All 3 colors on screen side-by-side in motion (walking or shrugging shoulders, sleeves flexing). On-screen caption (76 chars): `Studio photos hide how heavyweight canvas hangs. Here are all 3 colors worn.`
  - **3–12s (Color cuts):** 3 seconds per color with clean labels: `[Color 1]` (work/shop context) → `[Color 2]` (commute/errands context) → `[Color 3]` (layered casual context). Same coat, different settings.
  - **12–15s (End frame):** All 3 together. Caption: `$145 · 3 colors · Free exchanges [terms].`
- **Primary text (opening line — 103 chars, fits before truncation):**
  > Three colors of the same $145 heavyweight canvas chore coat—shown moving on real people, not laid flat.
  >
  > `[Color 1]`, `[Color 2]`, and `[Color 3]`. Pick the one you'll wear daily—from `[setting 1]` to `[setting 2]`.
  >
  > Free exchanges `[window/condition]` if you want a different size or color `[confirm if color swaps are covered]`.
- **Headline (29 chars):** `All 3 colors worn | $145 coat`
- **Description (29 chars):** `Heavyweight canvas. 3 colors.`
- **CTA:** Shop Now
- **Single variable changed vs. B / metric to watch:** Replaces static studio flat-lay + badge with 3-color on-body motion and everyday context. Watch **3-sec hook rate, link CTR, CPC, and CPM** vs. B and vs. A's workshop-only audience.

---

**Two quick notes before launch:**
1. Confirm the exact conditions behind **free exchanges** (window, unworn requirement, return-label cost, and whether color swaps count) and put them directly beside the claim — do not label it "risk-free" unless full refunds are also free.
2. Fill the bracketed slots (`[color names]`, `[founder measurements]`, `[actual shop item]`, `[exchange terms]`) before shooting; if Variant C's `0.88%` turns out to be `CTR (All)`, pull the true `CTR (Link)` and `CPC (Link)` columns before finalizing your baseline comparison.
