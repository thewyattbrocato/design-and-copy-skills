### 1. What the data actually says

Across the 14 days, you spent **$2,000** for **29 purchases** (**$68.97 blended CPA**; **$4,205 gross revenue** / **2.10x gross ROAS** assuming one $145 coat per order with no discounts, shipping revenue, returns, or COGS deducted).

| Variant | Spend | ~Impr. | ~Clicks | 3-sec Hook | CTR | CPC | Purch. | ~CVR | CPA (95% CI†) | ~Gross ROAS |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **A** (Workshop wear-test, problem hook) | $620 | ~31.0k | ~449 | 34% | 1.45% link | $1.38 | 14 | ~3.1% | **$44.29** ($26–$81) | ~3.27x |
| **B** (Studio flat-lay + 'Shop Now') | $580 | ~30.0k | ~276 | 18% | 0.92% link | $2.10 | 6 | ~2.2% | **$96.67** ($44–$263) | ~1.50x |
| **C** (Stitching & pocket macro)\* | $610 | ~35.5k\* | ~313\* | 31% | 0.88% CTR\* | $1.95 | 5 | ~1.6%\* | **$122.00** ($52–$376) | ~1.19x |
| **D** (Founder 15-sec fit check) | $190 | ~8.9k | ~136 | 28% | 1.52% link | $1.40 | 4 | ~2.9% | **$47.50** ($19–$174) | ~3.05x |

*Derived estimates (`~`) assume consistent denominators: `clicks = spend / CPC`, `impr = clicks / CTR`, `CVR = purchases / clicks`, `gross ROAS = purchases × $145 / spend`.*  
*\*Variant C is labeled `CTR` rather than `link CTR`. If that is CTR (All), its true link CTR is lower and its derived impressions/clicks/CVR are off.*  
*†Exact Poisson (Garwood) 95% intervals holding spend fixed. They illustrate small-sample purchase uncertainty only — they do not account for auction variance or predict future CPA.*

**Key patterns:**
- **The clearest split is at the click, not yet at the purchase.** Variants showing a person wearing the coat (**A & D**) drew **1.45%–1.52% link CTR** and **$1.38–$1.40 CPC**. Product-only shots (**B & C**) drew **0.88%–0.92% CTR** and **$1.95–$2.10 CPC** (~30% more expensive per click).
- **Variant C stops the scroll, then fails to convert interest into a click.** Its 31% 3-sec hook rate nearly matches A (34%) and beats D (28%), yet CTR falls to 0.88% (~2.8 clicks per 100 3-sec views vs. ~4.3 for A and ~5.4 for D). Macro stitching earns attention, not buying intent on its own.
- **Variant B loses at the first frame.** Lowest hook rate (18%), low link CTR (0.92%), and highest CPC ($2.10).
- **Bottom-of-funnel CPA is directional, not proven.** Individually, pairwise differences in purchases per dollar are not statistically significant at α = 0.05 (exact Poisson rate-ratio tests: A vs B `p = 0.12`, A vs C `p = 0.06`, A vs D `p = 1.00`, B vs C `p = 0.77`). Post-hoc pooling **A + D** ($810, 18 purchases, $45.00 CPA) versus **B + C** ($1,190, 11 purchases, $108.18 CPA) gives `p = 0.02` — useful as an exploratory hypothesis ("worn/in-use video beats product-only"), **not** proof of what either format will deliver next.

---

### 2. Keep, pause, and be careful interpreting

**Keep**
- **Variant A — keep as your control.** It accounts for 48% of purchases (14 of 29) on 31% of spend with the strongest hook (34%) and lowest CPC ($1.38). Keep it running as the benchmark; increase spend gradually and watch marginal CPA rather than assuming average CPA holds.
- **Variant D — keep and fund properly.** Its CTR (1.52%) and CPC ($1.40) sit right beside A, but it received less than a third of the budget ($190). Four purchases are far too few to scale aggressively or kill.

**Pause**
- **Variant C — pause as a standalone ad, keep the footage.** At $122.00 CPA (84% of the $145 coat price, leaving $23 before COGS, shipping, fees, and exchanges), it shouldn't absorb cold spend solo. Reuse those 31%-hook macro clips as **mid-video B-roll** inside worn ads.
- **Variant B — pause for cold feed traffic.** At $96.67 CPA (67% of the $145 price) with the weakest hook (18%) and highest CPC ($2.10), the flat-lay + "Shop Now" badge shows no upper-funnel strength to salvage on cold prospecting. (Flat-lays still belong on the product page, carousel detail cards, or warm retargeting.)

**Be careful interpreting**
1. **Small purchase counts swing wildly.** Shifting just 2 purchases moves A from $44.29 to $51.67, B from $96.67 to $72.50, or D from $47.50 to $95.00. As a rough sizing check, detecting a 2x difference in purchase rate between two equal-spend ads (80% power, α = 0.05) takes ~66 total purchases (~33 per arm).
2. **Uneven delivery (D = $190 vs. $580–$620).** Meta is not a randomized split test. D may have launched later, hit a different daypart/audience, or been throttled by the auction. Early winners also get extra algorithmic preference, compounding feedback loops.
3. **Metric-label inconsistencies.** Verify whether **C's `0.88% CTR`** is CTR (All) or Link CTR, and confirm whether **B's `18% 3-sec hook rate`** comes from a motion/looped flat-lay or a static placement — don't compare video 3-sec plays directly to static impressions.
4. **Missing funnel & attribution context.** These numbers don't tell us click-through vs. view-through attribution window (e.g., 7-day click / 1-day view), prospecting vs. retargeting split, frequency, or exact AOV (multi-coat orders or discounts).
5. **Profitability and exchange costs are unknown.** Without COGS, shipping, payment fees, and exchange rate, you can't confirm break-even CPA. **Free exchanges** also mean sizing-clarity creative (like D) matters for *net* margin, not just front-end CPA.
6. **Multiple variables changed at once.** A differs from B and C in format, human presence, setting, and hook angle simultaneously — these results narrow down the *bundle* to lean into, not the single isolated cause.

---

### 3. Three new Meta feed ad variants

No CPA or ROAS targets are promised here. Each variant isolates a distinct hypothesis grounded in the 14-day data and uses only the product facts you supplied, with `[brackets]` where real garment details, founder stats, or exchange terms must be filled before launch.

#### Variant E — Workshop Problem Hook + Macro Proof B-Roll (Hybrid of A + C)
- **Hypothesis:** Because A earned the click via a problem-led workshop hook (34% hook, 1.45% link CTR) and C held attention on macro detail (31% hook) without clicking (0.88% CTR), opening with a worn workshop problem and placing C's macro footage in seconds 3–9 should turn craftsmanship attention into qualified clicks.
- **Format:** 15–18 sec 4:5 feed video.
  - `0–3s`: Worn coat in real workshop motion showing `[exact problem filmed — e.g., stiff movement when reaching or pocket snag/sag]`. On-screen text names the friction.
  - `3–9s`: Cut directly to existing Variant C stitching & pocket macro clips, with VO/text explaining `[exact stitch/pocket detail shown]`.
  - `9–15s`: Back to worn full-body shots cycling through `[Color 1 / Color 2 / Color 3]`.
  - `15–18s`: End card over worn coat: `$145 · 3 colors · Free exchanges [window/terms]`.
- **Primary text:**
  > If a coat [exact problem shown in clip], it ends up staying on the hook.
  >
  > We filmed our heavyweight canvas chore coat through a real workshop task, then zoomed in on the pockets and stitching that take the wear.
  >
  > $145 in 3 colors, with free exchanges if you want a different size ([window/terms]).
- **Headline:** `Heavyweight canvas chore coat ($145)`
- **Description:** `3 colors · Free exchanges [window/terms]`
- **CTA button:** `Shop Now`
- **What to judge it on:** Link CTR & CPC vs. Variant C (did context lift click-through?), plus purchases/CPA once spend supports a real read; guardrail on 3-sec hook rate vs. Variant A.

#### Variant F — Founder Fit-Check + 3-Color & Exchange Reassurance (Expanding D)
- **Hypothesis:** Because D matched A's CTR (1.52%) and CPC ($1.40) on limited spend ($190), answering the biggest online objection to a $145 coat — *will it fit over my layers?* — while visually showing all 3 colors and free exchanges should convert sizing-hesitant viewers (and is worth watching as a guardrail on exchange rate).
- **Format:** 15–20 sec 4:5 feed video.
  - `0–3s`: Founder straight to camera wearing the coat over `[shirt/layer shown]`, stepping back to show torso length and shoulder drape. On-screen text: `"[Height / build], wearing size [X]"`.
  - `3–10s`: Side/back turn and arm reach showing `[actual fit note — e.g., relaxed/true to size]` over `[layer shown]`.
  - `10–15s`: Fast jump-cuts in the same frame across `[Color 1]`, `[Color 2]`, and `[Color 3]`.
  - `15–20s`: Close with text overlay: `$145 · 3 colors · Free exchanges [window/terms]`.
- **Primary text:**
  > Buying a $145 coat online usually comes down to one question: will it fit over what you actually wear?
  >
  > I'm [height / weight] wearing a size [X] over [layer shown]. Here's how Kestrel's heavyweight canvas chore coat sits in the shoulders, sleeves, and length—plus all 3 colors side by side.
  >
  > Between sizes? Exchanges are free ([window/terms]).
- **Headline:** `See how the canvas chore coat fits`
- **Description:** `$145 · 3 colors · Free exchanges [window/terms]`
- **CTA button:** `Shop Now`
- **What to judge it on:** Purchase rate / CPA under equalized spend vs. Variant A and Variant D; secondary check on click-to-purchase CVR and post-purchase size-exchange rate.

#### Variant G — Candid "$145 Upfront" Worn Breakdown (Price Pre-Qualification)
- **Hypothesis:** Neither A nor D tested putting the **$145 price** in the first 3 seconds. Naming $145 immediately on a worn workshop walkthrough (not a flat-lay) tests whether filtering out price-mismatched scrollers before the click trades a slightly lower CTR for higher click-to-purchase CVR.
- **Format:** 15–20 sec 4:5 feed video.
  - `0–3s`: Person wearing the coat in the workshop, walking into frame. On-screen text: `"$145 chore coat—what you actually get"`.
  - `3–12s`: Three quick worn cuts matching three concrete details: (1) `[heavyweight canvas feel/drape shown]`, (2) `[pocket loaded with real item shown]`, (3) `[stitching/reinforcement clip from C]`.
  - `12–18s`: Quick flash of the 3 colors worn + end card: `$145 · 3 colors · Free exchanges [window/terms]`.
- **Primary text:**
  > $145 for a chore coat is real money, so here's what you're paying for—worn, not laid flat on a table.
  >
  > - [Detail 1 visible on camera, e.g., heavyweight canvas body]
  > - [Detail 2 visible on camera, e.g., pocket layout holding real item]
  > - [Detail 3 visible on camera, e.g., stitching shown in close-up]
  >
  > Available in 3 colors. Free exchanges if you need another size ([window/terms]).
- **Headline:** `What $145 gets you in a chore coat`
- **Description:** `3 colors · Free exchanges [window/terms]`
- **CTA button:** `Shop Now`
- **What to judge it on:** Click-to-purchase CVR and purchases per dollar vs. Variant A (expecting CTR may be lower if price filters casual browsers, so don't pause solely on CTR).

---

### Clean test notes before launching
- **Avoid starving variants like D:** Run E, F, G (plus A as control and D if you keep testing it unchanged) with an equal minimum spend or dedicated ad-set test budgets — and pre-set your spend/purchase stopping rule before reading winners.
- **Fill before publishing:** Confirm (1) exact `link CTR` vs. `CTR (All)` on C and asset type on B, (2) your break-even CPA after COGS/shipping/fees/exchanges, and (3) every `[bracket]` slot above so copy matches what's shown on camera and your real exchange terms.
