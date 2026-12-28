### What the 14-day data actually says

Across **$2,000 total spend**, the 4 ads generated **29 purchases** (**$68.97 blended CPA**). All four reported CPAs match spend ÷ purchases. The table below adds derived funnel estimates (calculated from spend, CPC, and CTR, so treat them as approximate due to rounding):

| Variant | Spend | 3-sec hook | CTR | CPC | Implied clicks | Implied impr. / CPM | Purchases | Reported CPA | Implied purch./click | 95% CPA interval* |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **A** (Workshop wear-test, problem hook) | $620 | 34% | 1.45% link | $1.38 | ~449 | ~31.0k / $20.01 | 14 | $44.29 | ~3.1% | $26–$81 |
| **B** (Studio flat-lay + “Shop Now” badge) | $580 | 18% | 0.92% link | $2.10 | ~276 | ~30.0k / $19.32 | 6 | $96.67 | ~2.2% | $44–$263 |
| **C** (Stitching & pocket macro) | $610 | 31% | **0.88% CTR**† | $1.95 | ~313 | ~35.5k / $17.16 | 5 | $122.00 | ~1.6% | $52–$376 |
| **D** (Founder 15-sec fit check) | $190 | 28% | 1.52% link | $1.40 | ~136 | ~8.9k / $21.28 | 4 | $47.50 | ~2.9% | $19–$174 |

*\*Exact Poisson 95% intervals assuming fixed spend and independent purchases; Meta delivery and attribution variance make true uncertainty wider.*  
*†Variant C is labeled “CTR” rather than “link CTR.” If Ads Manager pulled CTR (all), its true link CTR is lower and CPC/impression estimates shift.*

**Where each ad worked or broke:**
- **The clearest measured gap is traffic efficiency, not confirmed conversion rate.** With hundreds of clicks per ad, **A** and **D** (1.45%–1.52% link CTR, ~$1.38–$1.40 CPC) drove clicks roughly 30%+ cheaper than **B** and **C** ($1.95–$2.10 CPC). By contrast, implied click-to-purchase rates (1.6%–3.1%) are not statistically separated at these counts (*p* = 0.25–1.00 pairwise).
- **Variant A (winner so far):** Strongest scroll-stop (34%), strong link CTR (1.45%), lowest CPC ($1.38), and lowest CPA ($44.29). Problem-led framing paired with real workshop movement worked through the whole funnel we can see.
- **Variant B (top-of-funnel fail):** Weakest hook (18%), weak link CTR (0.92%), highest CPC ($2.10). A studio flat-lay with a stamped “Shop Now” badge failed to stop thumbs on cold feed. *(Verify whether B was a static image or looped clip since a 3-sec hook rate usually tracks video.)*
- **Variant C (hook-to-intent gap):** Its **31% 3-sec hook rate** nearly tied A’s 34% — people *did* pause for stitching and pocket close-ups — yet CTR dropped to 0.88% and CPA climbed to $122.00. Close-up craft texture buys attention without fit, body context, or offer framing, so viewers either kept scrolling or clicked out of curiosity.
- **Variant D (promising, too early):** Best link CTR (1.52%) and near-lowest CPC ($1.40), with 4 purchases ($47.50 CPA) — but on only **$190 spend (~136 clicks)**. At that volume, 2 fewer purchases would make CPA **$95.00**; 2 more would make it **$31.67**.

---

### What to keep, pause, or be careful interpreting

- **Keep as control — Variant A:** Keep it live and unchanged as your benchmark while testing new variants against it. Check frequency before raising budget.
- **Keep gathering spend (don’t scale aggressively or kill) — Variant D:** Give it enough controlled spend to reach meaningful click/purchase volume before judging it against A. First confirm *why* it only spent $190 (later launch date, manual ABO cap, or CBO favoring A/B/C).
- **Pause on cold feed — Variant B:** Lowest hook rate and highest CPC over ~30k implied impressions with $580 spent. Save flat-lay photography for retargeting or catalog tests rather than cold feed.
- **Pause as standalone, salvage the footage — Variant C:** Stop spending cold budget on the macro alone, **but keep the B-roll.** A 31% hook rate shows the detail shots stop thumbs — they belong *inside* a workshop or fit-check ad as proof, not by themselves.
- **Be careful interpreting:**
  1. **Low purchase volume:** 29 total purchases is directional, not conclusive. Pairwise exact tests on purchases per dollar give **A vs. B: *p* ≈ 0.12**, **A vs. C: *p* ≈ 0.06**, and **A vs. D: *p* = 1.00**; pooling B+C gives **A vs. B+C: *p* ≈ 0.03** (exploratory). That supports shifting budget off B/C toward A and new tests, not declaring final certainty.
  2. **Missing unit economics:** Assuming 1 coat per order at $145, 29 purchases ≈ **$4,205 gross revenue** (~2.10x gross revenue/spend) — *not* profit or true ROAS. Without COGS, shipping, discounts, multi-unit AOV, and **free-exchange** shipping/restocking rates, we don’t know your break-even CPA.
  3. **Missing funnel & setup context:** Landing-page views, Add-to-Cart, Initiate Checkout, frequency, ThruPlay/hold rate, placement mix (Feed vs. Reels/Stories), attribution window, and whether A–D shared one ad set/CBO are all missing.
  4. **Confounded creative tests:** A–D varied format, hook, and visual simultaneously, so we know which *packages* outperformed — not yet whether the problem hook, workshop setting, or video motion drove A’s lead.
  5. **Variant C metric label:** Confirm whether `0.88% CTR` is link CTR or CTR (all) before comparing directly to A/B/D.

---

### 3 new Meta feed ad variants

Each variant changes **one deliberate variable** against a specific baseline from the data. No CPA or ROAS outcomes are projected — judge winners on **CPA / purchases** once spend reaches decision volume, using 3-sec hook rate and link CTR as diagnostics.

---

#### Variant E — Workshop Wear-Test + Macro Proof Mid-Roll
**Placement / Format:** Meta feed (FB/IG), 4:5 video (15–20 sec)  
**Test vs. Control:** Control = **Variant A**  
**Single variable changed:** Mid-video proof shot (insert C’s stitching & pocket macro B-roll after A’s opener).  
**Hypothesis:** Adding close-up construction proof *inside* A’s proven workshop hook retains scroll-stop and gives detail-focused buyers tangible proof without C’s context-free curiosity drop-off.  
**Primary metric:** CPA / purchases vs. A *(diagnostics: 3-sec hook rate, link CTR).*

> **Test note:** To isolate the mid-roll change cleanly against A, **reuse A’s exact existing opening 0–3s, primary text, headline, link description, and landing page.** Use the copy below only if launching E as a refreshed standalone unit.

- **Visual & shot sequence:**
  - **0–3s:** Reuse Variant A’s exact opening workshop wear-test clip and spoken problem hook.
  - **3–8s:** Cut in Variant C’s stitching and pocket macro footage. On-screen text: `[Verified stitch or pocket spec]`
  - **8–13s:** Cut back to full coat on a person moving in the workshop, showing pockets in use with `[everyday tool or item]`.
  - **13–17s:** End frame showing all 3 colors on a bench or hook (no stamped “Shop Now” badge).
- **Primary text:**
  Heavyweight canvas, built for real workdays — not studio shelves. $145 in 3 colors, with free exchanges.

  Close-up look at [stitch/pocket detail], then full-body workshop movement. [Fabric weight, e.g., __ oz] canvas. Available in [color 1 / color 2 / color 3].
- **Headline:** Heavyweight Canvas — $145
- **Link description:** 3 colors. Free exchanges.
- **CTA button:** Shop Now

---

#### Variant F — Founder Fit Check + Upfront Qualification
**Placement / Format:** Meta feed (FB/IG), 4:5 video (15 sec)  
**Test vs. Control:** Control = **Variant D**  
**Single variable changed:** Upfront buyer qualification (`$145`, `3 colors`, `free exchanges`, and `[height / size worn]` surfaced in the opening seconds and before the mobile fold).  
**Hypothesis:** Stating price, sizing context, and free exchanges before the click reduces hesitation and filters out window-shoppers, improving click-to-purchase efficiency vs. D while holding D’s strong fit-check CTR.  
**Primary metric:** CPA / purchases vs. D *(diagnostics: link CTR, implied purchase/click rate, CPC).*

- **Visual & shot sequence:**
  - **0–3s:** Founder standing in natural light wearing the coat (open then buttoned), rolling shoulders / reaching forward. Small on-screen ID label: `Founder · Kestrel Workwear`
  - **3–8s:** Side and back turn showing sleeve length and room over `[layer worn]`. On-screen text: `[Height / build / size worn]`
  - **8–12s:** Hands in pockets, show drape, hold up the other 2 colorways.
  - **12–15s:** Clean end-frame text: `$145 · 3 colors · Free exchanges`
- **Spoken opener (0–3s):** `Founder fit check on our $145 coat.`
- **Primary text:**
  Founder fit check: [height/size worn] in our $145 heavyweight canvas chore coat. 3 colors, free exchanges.

  See shoulder room, sleeve length, and pocket drape in natural light before ordering. Compare [color 1 / color 2 / color 3] on the product page.
- **Headline:** Founder Fit Check — $145
- **Link description:** 3 colors. Free exchanges.
- **CTA button:** Shop Now

---

#### Variant G — Worn-in-Workshop Static Feed Ad
**Placement / Format:** Meta feed (FB/IG), 4:5 static image  
**Test vs. Control:** Replaces **Variant B** (studio flat-lay + stamped badge)  
**Single variable changed:** Real-body workshop photography and clean editorial typography instead of a studio flat-lay with a stamped “Shop Now” badge.  
**Hypothesis:** Showing the chore coat worn in a workshop setting with price and color count visible — while keeping the CTA strictly in Meta’s native button — improves thumbstop/click efficiency vs. B’s 18% hook and $2.10 CPC and adds a viable non-video format to the mix.  
**Primary metric:** CPA / purchases vs. B (then benchmark against A once spend is comparable) *(diagnostics: link CTR, CPC).*

- **Visual concept:** Single natural-light photograph shot in a real workshop (no seamless studio backdrop, no fake UI button or stamped “Shop Now” badge). Waist-up shot of a person wearing the coat mid-task or hands in pockets, with the other 2 colors visibly hung on a hook or draped across a workbench behind them.
- **On-image text (clean, legible at mobile thumbnail size):** `Heavyweight canvas. 3 colors. $145.`
- **Primary text:**
  Shot in the workshop so drape, sleeve length, and pocket placement read honestly — with free exchanges.

  [Fabric weight, e.g., __ oz] canvas chore coat with [key stitch or pocket detail]. See all 3 colors on the product page.
- **Headline:** Kestrel Chore Coat — $145
- **Link description:** 3 colors. Free exchanges.
- **CTA button:** Shop Now

---

**Before launch:**
- Replace every bracketed placeholder (`[fabric weight]`, `[stitch/pocket detail]`, `[color 1 / color 2 / color 3]`, `[height/size worn]`, `[layer worn]`) with verified specs only — keep claims off anything unconfirmed.
- Confirm landing-page message match: the destination page should immediately show **$145**, all **3 colors**, sizing/fit details, and the **free exchanges** terms right next to the buy box.
