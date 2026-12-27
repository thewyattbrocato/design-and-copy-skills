## 1. What the data actually says

Across 14 days, total spend is **$2,000** for **29 purchases** (**$68.97 blended CPA**). Separating **top-of-funnel** (tens of thousands of implied impressions) from **bottom-of-funnel** (4–14 purchases per ad) is the key read here.

*Implied columns are derived from the supplied spend, CPC, and CTR, assuming `CPC` and `CTR` use the same click definition and 1 coat ($145) per order. Gross ROAS excludes COGS, shipping, payment fees, and free-exchange shipping costs.*

| Variant | Spend | 3s Hook | CTR (label as given) | CPC | Implied clicks | Purchases | CPA | Exact 95% Poisson CPA range | Implied click→purch | Gross ROAS @ $145 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **A** — Workshop wear-test (problem hook) | $620 | 34% | 1.45% link CTR | $1.38 | ~449 | 14 | $44.29 | $26–$81 | ~3.1% | 3.27x |
| **B** — Studio flat-lay + "Shop Now" | $580 | 18% | 0.92% link CTR | $2.10 | ~276 | 6 | $96.67 | $44–$263 | ~2.2% | 1.50x |
| **C** — Stitching & pocket macro | $610 | 31% | 0.88% CTR *(verify)* | $1.95 | ~313 | 5 | $122.00 | $52–$376 | ~1.6% | 1.19x |
| **D** — Founder 15-sec fit check | $190 | 28% | 1.52% link CTR | $1.40 | ~136 | 4 | $47.50 | $19–$174 | ~2.9% | 3.05x |

**Funnel read by variant:**
- **A is the clearest working baseline:** Strongest scroll-stop (`34%`), lowest CPC (`$1.38`), high link CTR (`1.45%`), and most purchase volume (`14`). At $44.29 CPA (3.27x gross), it leads on both attention and revenue efficiency.
- **B failed at the top of the funnel:** Lowest hook rate (`18%`), weak link CTR (`0.92%`), highest CPC (`$2.10`). At $96.67 CPA (1.50x gross), the studio flat-lay + "Shop Now" badge did not earn attention or clicks cheaply enough to justify continuing.
- **C split between hook and action:** Its macro visual *stopped* thumbs nearly as well as A (`31%` vs. `34%`), but failed to generate clicks (`0.88%` CTR, `$1.95` CPC) and had the lowest implied click-to-purchase rate (`~1.6%` vs. A's `~3.1%`) and highest CPA (`$122.00`, `1.19x` gross). Viewers looked at the craft detail without enough product, fit, or price context to buy.
- **D is promising, not proven:** Highest link CTR (`1.52%`) and essentially tied with A on CPC (`$1.40`) and CPA (`$47.50`), with a slightly lower hook (`28%`). However, it only received **$190** (~8,900 implied impressions, **4 purchases**).

---

## 2. Keep, pause, and be careful interpreting

### Decisions
- **Keep A (Control):** Run as the primary benchmark and control arm.
- **Keep D — low sample, do not call yet:** Keep D live and give it enough spend to reach meaningful purchase volume alongside A. Check why it only spent `$190` (budget/CBO delivery skew vs. later launch date).
- **Pause B:** Weakest hook (`18%`), highest CPC (`$2.10`), weak link CTR (`0.92%`), and `1.50x` gross ROAS at `$96.67` CPA on `$580` spend.
- **Pause C as a standalone ad, salvage the footage:** Stopping at `31%` is worth reusing, but running the macro shot as an unframed cold opener drove `$122.00` CPA (`1.19x` gross) on `$610` spend. Test it *inside* A's narrative (Variant 1 below) instead of letting it open alone.

### Be careful interpreting
1. **Purchase counts are too small for classic statistical certainty.** Using exact two-sided binomial tests on purchases per dollar spent vs. A: A vs. B is `p ≈ 0.12`, A vs. C is `p ≈ 0.06`, and A vs. D is `p ≈ 1.00`. Even detecting a 2x CPA gap (80% power, 95% confidence) typically takes roughly ~25–50 purchases *per arm* (~74 total), and separating `$44.29` from `$47.50` would take thousands. Pausing B and C is a practical budget-protection decision grounded in weak upstream metrics *plus* thin gross ROAS (`1.19x–1.50x`)—not proof that they could never convert. By contrast, top-of-funnel **hook and CTR gaps** (A vs. B and A vs. C) rest on ~30k–35k implied impressions and are far more solid, assuming equal delivery and matching definitions.
2. **Metric-definition mismatches to verify in Ads Manager:**
   - **C says `0.88% CTR`, not `link CTR`:** If that is `CTR (All)`, actual link CTR is likely lower than 0.88%, making C's click-efficiency even weaker than it looks (and breaking any apples-to-apples comparison of implied impressions/CPM).
   - **B reports an `18%` 3-sec hook rate** despite being called a studio flat-lay: confirm whether B is actually an animated/video export, or how Meta reported video views on it.
   - **CPC definition** is unstated: confirm every row is `CPC (cost per link click)`, not `CPC (All)`.
3. **Missing context before scaling or declaring winners:** No **CPM, impressions, frequency, ThruPlay/hold rate, landing page views (LPVs) vs. link clicks, attribution window** (e.g., 7d click / 1d view), **launch dates**, or **audience/placement breakdown** (cold vs. retargeting). Also missing **unit economics** (COGS, outbound shipping, payment fees, and the round-trip shipping cost of free exchanges), so break-even CPA is unknown.
4. **Delivery confound on D:** If all four ran in one ad set/CBO, Meta's algorithm starved D after early randomness; if D launched later, day-of-week/seasonality confounds comparing D directly to A/B/C.

---

## 3. Three new Meta feed ad variants

Each variant isolates **one deliberate creative change** against a live control (A or D), keeping everything else locked so the next read actually teaches something. No CPA or ROAS outcomes are projected—let spend/purchase volume decide.

### Variant 1 — Workshop Wear-Test + Macro Proof Beat *(tests C's footage inside A)*
*Single variable vs. Control A: middle video beat (`3–10s`). Lock opening hook, primary text, headline, description, and CTA button identical to Control A (paste-ready baseline below if standardizing both arms).*

- **Video beats (15s):**
  - `0–3s` (locked): Exact Control A workshop wear-test opener.
  - `3–10s` (changed): Cut in Variant C's close-up stitching and pocket macro footage while the coat moves in use.
  - `10–15s` (locked): Return to Control A's full-coat workshop outro + end card (`$145 · 3 colors · Free exchanges`).
- **On-screen text (0–3s):** `Built for real shop work` *(keep A's exact text if A already has one)*
- **Spoken opener (0–3s):** `[Keep Variant A's exact opening line.]`
- **Primary text:**
  Light jackets quit mid-project. Kestrel's $145 heavyweight canvas chore coat: 3 colors, free exchanges.

  Watch it move in the workshop, see the stitching and pocket detail up close, and choose from [color 1, color 2, color 3]. Exchange terms: [window/condition].
- **Headline:** `Heavyweight Canvas — $145`
- **Link description (optional):** `3 colors · Free exchanges`
- **CTA button:** `Shop Now`

---

### Variant 2 — Workshop Wear-Test + Upfront Price/Exchange Hook *(qualifies clicks early)*
*Single variable vs. Control A: opening `0–3s` hook + primary opening line. Lock `3–15s` body footage, headline, description, and CTA button identical to Control A.*

- **Video beats (15s):**
  - `0–3s` (changed): Open on Control A's first workshop frame with price/exchange overlay instead of the problem-only hook.
  - `3–15s` (locked): Exact Control A body footage, pacing, and end card.
- **On-screen text (0–3s):** `$145 canvas coat. Free exchanges.`
- **Spoken opener (0–3s):** `"One forty-five canvas coat. Free exchanges included."`
- **Primary text:**
  Built for the shop floor—heavyweight canvas chore coat at $145. Available in 3 colors with free exchanges.

  Watch the workshop wear test above and choose from [color 1, color 2, color 3]. Exchange terms: [window/condition].
- **Headline:** `Heavyweight Canvas — $145`
- **Link description (optional):** `3 colors · Free exchanges`
- **CTA button:** `Shop Now`

---

### Variant 3 — Problem-Led Opener → Founder 15-Sec Fit Check *(borrows A's hook for D)*
*Single variable vs. Control D: opening `0–3s` hook. Lock `3–15s` founder fit-check footage, setting, headline, description, and CTA button identical to Control D (paste-ready baseline below if standardizing both arms).*

- **Video beats (15s):**
  - `0–3s` (changed): Open in the founder's setting reaching/moving in the coat with problem-led text and a visible `Kestrel founder` label (never framed as an organic customer find).
  - `3–15s` (locked): Exact Control D founder fit-check body + end card (`$145 · 3 colors · Free exchanges`).
- **On-screen text (0–3s):** `Stiff coats restrict reach. Founder fit check.`
- **Spoken opener (0–3s):** `"Stiff coats bind up when reaching."` *(or swap to the exact problem named in Variant A)*
- **Primary text:**
  Kestrel founder fit check: how our $145 heavyweight canvas chore coat fits and moves. 3 colors, free exchanges.

  Watch the 15-second walkthrough for [fit/layering note] and choose from [color 1, color 2, color 3]. Exchange terms: [window/condition].
- **Headline:** `Founder Fit Check — $145`
- **Link description (optional):** `3 colors · Free exchanges`
- **CTA button:** `Shop Now`

---

### Locked-variable test plan

| Test ID | Arm vs. Control | Single dimension varied | What stays locked | Falsifiable hypothesis | Primary metric *(diagnostics only)* |
|---|---|---|---|---|---|
| **T1** | Variant 1 vs. **A** | Middle body beat (`3–10s`: macro proof inserted) | Hook, audience, placement, offer, headline, CTA | Adding C's macro detail *after* A's problem-led opener improves post-click conversion and lowers CPA vs. A without losing A's link CTR. | **CPA** *(3s hold rate, link CTR, LPV→purchase)* |
| **T2** | Variant 2 vs. **A** | Opening `0–3s` hook + primary opening line (`$145` + free exchanges upfront) | `3–15s` footage, audience, placement, headline, CTA | Qualifying price and exchange terms upfront filters curiosity clicks, lifting click→purchase rate and lowering CPA vs. A even if 3s hook/CTR dip. | **CPA** *(3s hook, link CTR, LPV→purchase)* |
| **T3** | Variant 3 vs. **D** | Opening `0–3s` hook (problem-led reach opener) | Founder body footage, setting, offer, headline, CTA | Leading D with a problem-first opener lifts 3s hook rate toward A while keeping D's link CTR and lowering CPA vs. D. | **CPA** *(3s hook, link CTR, LPV→purchase)* |

- Before launch, fill `[color 1, color 2, color 3]`, `[window/condition]` for free exchanges (placed beside the claim at equal weight), and `[fit/layering note]`, and verify `link CTR` / `CPC (link)` / B's asset format in Ads Manager plus your break-even CPA after COGS, shipping, and exchange costs.
- Confirm the destination product page states **$145**, **3 colors**, and the exact **free exchange terms** immediately above the fold, and allocate balanced test spend (avoiding starving D or Variant 3 inside one unguarded CBO) before judging winners.
