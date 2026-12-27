### 1. What the data actually says

Across **$2,000 spend** and **29 purchases**, blended CPA is **$68.97**. Assuming 1 full-price coat per order ($145 gross, before COGS, shipping, discounts, taxes, or exchange shipping costs), blended gross revenue is **$4,205 (2.10x gross ROAS)**.

Derived funnel metrics (calculated from your spend, CPC, CTR, and purchase counts — verify directly in Ads Manager, especially for Variant C):

| Variant | Spend | Hook Rate | CTR (as labeled) | CPC | Implied Clicks | Implied Impr. | Implied CPM | Purch. | Implied CVR | CPA | Exact 95% Poisson CPA CI* | $145 − CPA (pre-COGS) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- | ---: |
| **A** (Workshop wear-test, problem hook) | $620 | 34% | 1.45% link | $1.38 | ~449 | ~30,985 | ~$20.01 | 14 | ~3.12% | $44.29 | $26 – $81 | $100.71 |
| **B** (Studio flat-lay + 'Shop Now') | $580 | 18% | 0.92% link | $2.10 | ~276 | ~30,021 | ~$19.32 | 6 | ~2.17% | $96.67 | $44 – $263 | $48.33 |
| **C** (Stitching & pocket macro) | $610 | 31% | 0.88% *(not "link")* | $1.95 | ~313 | ~35,548 | ~$17.16 | 5 | ~1.60% | $122.00 | $52 – $376 | $23.00 |
| **D** (Founder 15-sec fit check) | $190 | 28% | 1.52% link | $1.40 | ~136 | ~8,929 | ~$21.28 | 4 | ~2.95% | $47.50 | $19 – $174 | $97.50 |

*\*Exact two-sided 95% Garwood Poisson intervals for CPA at constant spend (not posterior probabilities; they show how wide the statistical uncertainty is at 4–14 purchases).*

Three distinct takeaways emerge:

1. **The click-efficiency gap is the strongest signal in the table.** A and D drove **58–73% higher CTR** and **28–34% lower CPC** than B and C. Because implied impressions are ~9k–36k per ad, normal-approximation z-tests separate A and D from B and C cleanly (e.g., A vs B: z ≈ 6.0; A vs C: z ≈ 6.9; D vs B: z ≈ 4.9; D vs C: z ≈ 5.4 — *caveat below: this was not a randomized split test*).
2. **Attention and action broke apart in two different ways:**
   - **B failed at the scroll-stop:** 18% hook rate (47% below A, 42% below C), yet among people who stopped, implied clicks per 3-sec view was ~5.1% (higher than A's ~4.3%).
   - **C stopped thumbs, then lost the click:** 31% hook rate (second best), yet only ~2.8% implied clicks per 3-sec view (lowest by far). People looked at the texture and scrolled on without a reason to buy.
3. **CPA rankings are directional, not statistically proven.** Pairwise exact two-sided Poisson rate-ratio tests (purchases per dollar spent) do not clear α = 0.05:
   - A vs B: 2.18x rate ratio, **p = 0.12**
   - A vs C: 2.75x rate ratio, **p = 0.064**
   - A vs D: 1.07x rate ratio, **p = 1.00**
   - Point-estimate CVR (3.12% A, 2.95% D, 2.17% B, 1.60% C) also fails significance pairwise (all p ≥ 0.19). Roughly half of A's point-estimate CPA edge vs B comes from cheaper clicks (1.52x) and half from higher point-estimate CVR (1.43x); vs C, 1.41x comes from CPC and 1.95x from CVR.
   - *Exploratory post-hoc check (not a pre-specified test):* pooling "coat on a real person" (A+D: 18 purchases / $810 = **$45.00 CPA**) vs "static/macro only" (B+C: 11 purchases / $1,190 = **$108.18 CPA**) gives a nominal p = 0.022 — worth treating as a **hypothesis to test**, not proof of causation.

---

### 2. What to keep, pause, and be careful interpreting

**Keep**
- **Keep A as your control** and scale gradually. It accounts for 31% of spend and 48% of purchases (14/29), leads hook rate (34%) and CPC ($1.38), and has the tightest CPA interval ($26–$81). Don't assume $44.29 holds flat as spend rises.
- **Keep D — isolate and fund it before judging CPA.** It matches A on link CTR (1.52%) and CPC ($1.40), with 4 purchases on $190 (9.5% of spend). Check why it received so little spend (launched late? starved by Meta's optimizer?), then give it comparable spend (~$600+) before putting it next to A.

**Pause**
- **Pause B in cold feed.** Weakest hook rate (18%), highest CPC ($2.10), $96.67 CPA (only $48.33 left per coat before COGS and fulfillment). Hold the flat-lay for retargeting or a 1–2 second color lineup frame inside video ads.
- **Pause C as a standalone ad, keep the footage.** Weakest CTR (0.88%), $122.00 CPA (only $23.00 left before COGS). Repurpose its 31%-hook macro clips as **mid-video proof cutaways** inside on-body videos, where the viewer already understands what the coat is and why to click.

**Be careful interpreting**
- **Metric mismatch on C:** A, B, and D say `link CTR`; C says `CTR`. If C's 0.88% is *CTR (all)* (includes likes, expands, "see more"), its actual link CTR is lower and its CPC may also be CPC (all). Pull `CTR (link)` and `CPC (link)` for all four ads before comparing.
- **3-sec hook rate on B and C:** That is usually a video metric. Confirm whether B and C are animated/video assets or whether there is a reporting column mismatch.
- **Auction confounding (not a randomized test):** Meta optimizes spend toward early signals and can route different ads to different placements/audiences (note C's lower ~$17.16 CPM, which often shows up with engagement-heavy inventory). Also check **prospecting vs retargeting overlap**, **frequency**, and **1-day vs 7-day click + view-through** attribution.
- **Conversion lag & winner's curse:** On a $145 apparel purchase, late-window clicks may not have converted yet. Picking the best of 4 variants off 29 total purchases inflates the apparent winner — expect some regression to the mean on A.
- **Missing economics:** You need COGS, shipping, payment fees, discounts, actual AOV (multi-coat orders?), and **exchange rate** (free exchanges carry two-way shipping cost) to know your real break-even CPA.
- **Statistical power reality:** To detect a **2.0x** difference in purchase rate per dollar (80% power, α = 0.05, two-sided, equal spend) takes ~**74 total purchases** (~$5,100 total spend at $69 CPA, ~$3,700 at $50). To detect a **1.5x** lift takes ~**199 total purchases** (~$13,700 at $69 CPA). On small budgets, treat 14-day CPA reads as directional alongside CTR, CPC, and ATC/checkout rates.

---

### 3. Three new Meta feed ad variants

Each variant isolates one hypothesis from the data using only facts you provided ($145, heavyweight canvas chore coat, 3 colors, free exchanges). Bracketed slots mark details to fill before launch — no specs, color names, quotes, or exchange windows have been invented.

#### Variant E — Workshop Problem Hook + Macro Proof Cutaways
- **Hypothesis:** Keeping A's workshop motion/problem frame (34% hook, 1.45% link CTR) while placing C's 31%-hook stitching and pocket macro *inside* the video (instead of standalone) gives viewers tactile proof with context, addressing C's attention-to-click drop.
- **Format:** 15–18s 4:5 Meta feed video, captions burned in.
- **Shot flow:**
  - `0–3s` — Reuse/tighten A's workshop wear-test opener (coat in real motion — reaching, bending, loading a pocket). On-screen text: *"Shop coats take a beating at the pockets and shoulders. Here's ours up close."*
  - `3–10s` — Cut in Variant C's pocket and stitching macro clips *mid-use* (hand reaching into pocket, close look at seams). Caption: *"Close look at the pocket and stitching."* `[optional: swap in verified seam/canvas spec]`
  - `10–18s` — Full-body pull-back showing all 3 colors `[Color 1 / Color 2 / Color 3]`. End card: `Kestrel Workwear · $145 · Free exchanges [window/terms]`.
- **Primary text** *(113 chars — fits before mobile truncation)*:
  `Heavyweight canvas chore coat in motion — pockets and stitching up close. $145, 3 colors, free exchanges [terms].`
- **Headline** *(36 chars)*: `Heavyweight canvas chore coat — $145`
- **Link description** *(22 chars)*: `Free exchanges [terms]`
- **CTA button:** `Shop Now`

#### Variant F — Founder Fit Check + Free-Exchange Risk Reversal
- **Hypothesis:** Giving D's format (1.52% link CTR, $1.40 CPC) explicit sizing context and pairing it with your real free-exchange policy targets online sizing hesitation on a $145 coat without relying on studio polish.
- **Format:** 15–18s 4:5 handheld founder-to-camera video, workshop/natural light, captions burned in.
- **Shot flow:**
  - `0–3s` — Start mid-action (no "Hey guys" intro): founder pulling the coat on over a layer. On-screen text: *"Before you guess a size on a $145 chore coat, watch how it fits."*
  - `3–11s` — Founder states `[height, weight, size worn, shirt/layer underneath]`, raises arms, bends elbows, puts hands in pockets.
  - `11–18s` — Quick rack or cut through all 3 colors `[Color 1 / Color 2 / Color 3]`. On-screen text: `"Free exchanges [window/terms] if the size isn't right."`
- **Primary text** *(105 chars)*:
  `Watch how our $145 heavyweight canvas chore coat fits on [height/size]. 3 colors, free exchanges [terms].`
- **Headline** *(37 chars)*: `Chore coat fit check — free exchanges`
- **Link description** *(15 chars)*: `$145 · 3 colors`
- **CTA button:** `Shop Now`

#### Variant G — "$145 Up Front" Candid Breakdown (Click Qualification)
- **Hypothesis:** Putting "$145" in the opening 3 seconds filters out low-intent curiosity clicks (Variant C's failure mode) while repurposing all four existing asset types in one structured proof sequence.
- **Format:** 18–20s 4:5 video using existing footage, captions burned in. *(Keep it video so you test messaging angle, not static vs video format.)*
- **Shot flow:**
  - `0–3s` — Hand/founder setting the folded coat on a workbench. On-screen text: *"$145 chore coat. Here's what you're looking at."*
  - `3–12s` — Three fast, plain cuts:
    1. `"Heavyweight canvas"` — coat lifted/draped to show structure `[optional: verified fabric weight]`
    2. `"Pockets & stitching"` — Variant C macro clip `[optional: verified seam/pocket detail]`
    3. `"3 colors"` — 2-second use of Variant B's flat-lay or rack lineup `[Color 1 / Color 2 / Color 3]`
  - `12–20s` — Full-body shot from A or D + end card: `$145 · Free exchanges [window/terms]`.
- **Primary text** *(109 chars)*:
  `$145 for heavyweight canvas. See the coat, pockets, and stitching up close. 3 colors, free exchanges [terms].`
- **Headline** *(32 chars)*: `$145 canvas chore coat, up close`
- **Link description** *(22 chars)*: `Free exchanges [terms]`
- **CTA button:** `Shop Now`

---

### 4. How to test without repeating the same noise

- **Don't forecast CPA or ROAS.** I can't promise what E, F, or G will hit for CPA or ROAS — baseline sample is 29 purchases with wide intervals, auction delivery wasn't randomized, and landing-page CVR, margin, and exchange costs are unknown.
- **Test cleanly:** Instead of splitting $2,000 across 4–5 ads at once, run **A (control)** alongside **D** and **1–2 new variants** at equal/capped ad-set budgets (e.g., ~$600+ per arm) on **prospecting only**, verify `CTR (link)` and `CPC (link)` are uniform across columns, and track **primary:** CPA & purchases, **secondary:** hook rate, link CTR, CPC, clicks-per-3s-view, ATC rate, **guardrail:** exchange/return rate and CPM/frequency.

**Two items to fill/verify before launch:**
1. Replace `[terms]`, `[Color 1 / Color 2 / Color 3]`, and `[height/size]` (and optional verified specs) so terms sit right next to "free exchanges" and no unverified claims slip in.
2. Confirm Variant C's `0.88% CTR` is *link* CTR (not all clicks) and confirm whether B and C were video/animated assets before archiving B/C's benchmark numbers.
