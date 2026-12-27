## 1. What the 14-day data actually says

Across all four ads: **$2,000 total spend**, **29 purchases**, **$68.97 blended CPA**, and **$4,205 gross revenue** (~**2.10× gross ROAS**, assuming 1 coat at $145 per purchase with no discounts, before shipping, COGS, or exchange costs).

Derived figures below (`~clicks`, `~CVR`, `~impressions`, `gross ROAS`) are back-calculated from your supplied spend, CPC, CTR, and $145 price:

| Variant | Spend | 3-sec Hook | CTR (as labeled) | CPC | Purchases | CPA | ~Clicks | ~CVR (click→buy) | Gross Rev / ROAS |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **A** — Workshop wear-test video | $620 | 34% | 1.45% link | $1.38 | 14 | $44.29 | ~449 | ~3.12% | $2,030 / 3.27× |
| **B** — Studio flat-lay + `'Shop Now'` badge | $580 | 18% | 0.92% link | $2.10 | 6 | $96.67 | ~276 | ~2.17% | $870 / 1.50× |
| **C** — Stitching & pocket macro | $610 | 31% | 0.88% **CTR** *(unqualified)* | $1.95 | 5 | $122.00 | ~313 | ~1.60% | $725 / 1.19× |
| **D** — Founder 15-sec fit check | $190 | 28% | 1.52% link | $1.40 | 4 | $47.50 | ~136 | ~2.95% | $580 / 3.05× |

*(Derived `~clicks` and `~CVR` assume each row's CPC matches its CTR metric type.)*

**Funnel read:**
- **A is the current anchor:** 31.0% of total spend produced **48.3% of purchases** (14/29), leading on hook rate (34%), CPC ($1.38), implied click-to-purchase rate (~3.12%), and CPA ($44.29).
- **D mirrors A's efficiency on thin volume:** Highest link CTR (1.52%), nearly identical CPC ($1.40), and ~$47.50 CPA—but at just **$190 spend (9.5% of budget) and 4 purchases**. Directional only.
- **B breaks at the top of the funnel:** Worst 3-sec hook (18%), weak link CTR (0.92%), highest CPC ($2.10), and $96.67 CPA. A studio flat-lay gives no context for how a heavyweight coat moves or why it matters, and a baked-in `'Shop Now'` badge duplicates Meta's native CTA button (and risks looking like fake UI).
- **C stops the scroll, then stalls:** Nearly matches A's thumbstop (31% vs. 34%), then drops sharply to 0.88% CTR, $1.95 CPC, ~1.60% implied CVR, and $122.00 CPA. People pause on texture/craft, but macro shots alone do not show the coat worn, how it fits, or why to click through. Together, **B and C consumed 59.5% of spend ($1,190) for 37.9% of purchases (11/29)**.
- **Working hypothesis (not proven cause):** Human-in-context videos (A and D) both cleared 1.45%+ link CTR around $1.38–$1.40 CPC and sub-$50 CPA; product-only/detail-only creative (B and C) fell below 0.95% CTR, ~$1.95–$2.10 CPC, and near or above $100 CPA.

---

## 2. Keep, pause, or be careful interpreting

### Keep
- **Keep A** running as your control. Do not rewrite or replace its winning hook; use it as the baseline.
- **Keep D** running at modest spend until it has enough conversions to confirm or disprove whether its early ~$47.50 CPA holds.

### Pause
- **Pause B** — weakest hook and click efficiency, with no stage of the funnel suggesting a quick copy tweak saves it.
- **Pause C as a standalone ad**, but **keep the footage**. Repurpose the stitching and pocket macro clips as **mid-video B-roll proof** inside problem-led or fit-check videos.

### Be careful interpreting
- **Small sample and wide uncertainty:** 29 total purchases is thin. Illustrative 95% Poisson CPA intervals (assuming independent events) overlap heavily: **A [$26–$81]**, **B [$44–$263]**, **C [$52–$376]**, **D [$19–$174]**. On exact two-sided Poisson rate checks, **A vs. B** (`p = 0.12`), **A vs. C** (`p = 0.06`), and **A vs. D** (`p = 1.00`) are not individually separated; only pooling **A vs. B+C** separates at `p = 0.03`. Click-to-purchase Fisher checks are all `p ≥ 0.24`. Treat these as rough uncertainty bands, not formal causal p-values—Meta's delivery algorithm does not randomize audiences across ads.
- **Variant C metric ambiguity:** A, B, and D report `link CTR`, while C reports unqualified `CTR`. Confirm whether C's 0.88% is *CTR (all)* (likes, saves, profile taps); if so, its actual link CTR is even lower and its CPC basis needs checking before direct comparison.
- **Variant B `"3-sec hook rate"`:** Flat-lays are typically static images, so verify whether B is an animated/video flat-lay or a reporting/label quirk.
- **Missing funnel and business data:** You do not have **impressions/frequency** (needed to spot fatigue on A), **hold rate / ThruPlay**, **landing-page views / ATC / checkout / LP CVR** (needed to separate ad promise issues from PDP issues), **audience/placement/attribution window** (e.g., whether Meta fed D warmer traffic at low spend), or **COGS + free-exchange shipping cost** (needed to know whether ~$44–$48 CPA is actually profitable).

---

## 3. Three new Meta feed ad variants

**Setup:** Meta Feed (FB/IG), Purchase objective, cold prospecting. Every headline, mobile fold hook, and spoken opener is paced for mobile truncation and avoids personal-attribute `"you/your"` callouts, fake UI badges, and unstated specs.

### Variant 1 — Workshop wear-test + macro proof beat *(video, iterates on A)*
* **Visual & shot flow:** Open on A's workshop wear-test problem shot (`0:00–0:03`). Cut in C's close-up stitching and pocket macro clips at **`0:03–0:08`** as durability proof, then pull back to the coat in motion showing `$145 · 3 colors · free exchanges` on an end card.
* **On-screen hook (`0:00–0:03`):** `Workshop pocket test`
* **Spoken opener (`0:00–0:03`):** `Loaded pockets pull light jackets out of shape.`
* **Primary text:**
  > Light layers sag when pockets fill up. Watch our $145 heavyweight canvas chore coat through a workshop wear test. Close-up stitching and pockets included. Comes in 3 colors with free exchanges.
* **Headline:** `Heavyweight Canvas · $145`
* **Link description *(optional, FB)*:** `3 colors · Free exchanges`
* **CTA button:** `Shop Now`

### Variant 2 — Founder fit check + upfront exchange framing *(video, 15 sec, iterates on D)*
* **Visual & shot flow:** Founder stands facing camera wearing the coat (front, side turn, pocket reach) with plain upfront founder identification; close with a quick frame showing all 3 colorways side by side.
* **On-screen hook (`0:00–0:03`):** `Founder fit check · [Size worn]`
* **Spoken opener (`0:00–0:03`):** `I’m Kestrel’s founder—$145, free exchanges.`
* **Primary text:**
  > I’m [name], Kestrel founder. Here’s how the $145 heavyweight canvas chore coat fits—3 colors, free exchanges. Check shoulders and length on [height/size worn] before picking a size.
* **Headline:** `Fit Check · Free Exchanges`
* **Link description *(optional, FB)*:** `Heavyweight canvas · $145`
* **CTA button:** `Shop Now`

### Variant 3 — Workshop-in-use still *(static image, replaces B / tests format vs. A)*
* **Visual brief:** One sharp worn-in-workshop photograph showing the chore coat **in use with genuinely loaded pockets** (no studio flat-lay, no baked-in `'Shop Now'` button badge). One focal subject, readable on-image copy placed in open negative space.
* **On-image text:** `Loaded pockets. Coat holds shape.`
* **Primary text:**
  > Our heavyweight canvas chore coat is $145 in 3 colors, with free exchanges. See the stitching, pockets, and all 3 colors on the product page.
* **Headline:** `Canvas Chore Coat · $145`
* **Link description *(optional, FB)*:** `3 colors · Free exchanges`
* **CTA button:** `Shop Now`

---

### How to test them cleanly

| New Variant | Control | Single variable isolated | Hypothesis & primary decision metric |
|---|---|---|---|
| **V1** | **A** | Mid-video proof beat (adds C's macro stitching/pocket shots at `0:03–0:08`) | Keeping A's problem-led opener protects link intent while mid-watch macro proof reinforces build quality, tested on **CPA / purchases** *(hold rate & link CTR diagnostic)*. *(For strict isolation, first run this clip edit with A's exact existing copy, then test the refreshed copy separately.)* |
| **V2** | **D** | Opening offer/risk framing (leads with founder disclosure + `$145` + free exchanges upfront) | Addressing price and fit risk before the try-on improves click qualification over an unframed fit check, tested on **CPA / purchases** once both arms reach decision volume. |
| **V3** | **A** *(replaces B)* | Format (static workshop-in-use still vs. workshop video, same problem angle) | Tests whether a worn, problem-led still with no baked-in button can earn qualified clicks more efficiently than B, tested on **CPA / purchases** *(link CTR & CPC diagnostic)*. |

1. Fill `[name]`, `[Size worn]`, and `[height/size worn]` in Variant 2 before filming, and make sure the product photo for Variant 3 actually shows loaded pockets without sagging.
2. Confirm the destination product page shows `$145`, all 3 colors, stitching/pocket detail, and the exact free-exchange terms (window/shipping rules) alongside break-even CPA after COGS and exchange costs before scaling spend.
