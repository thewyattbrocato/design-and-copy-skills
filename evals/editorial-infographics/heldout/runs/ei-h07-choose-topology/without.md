Match each page's layout to the logic of its content. Even though both briefs sit on the same sustainability site, they should **share visual tokens** (type, color roles, footer style) while using **different structural templates** so a reader immediately sees whether they are scanning *independent corrections* or a *timed sequence*.

| Brief | Content relationship | Recommended layout | First-2-second takeaway |
| --- | --- | --- | --- |
| **A — Heat Pump Myths** | 4 independent contrast pairs (no sequence) | **4 stacked horizontal rows** in an asymmetric 2-column split (Myth ~40% / Reality ~60%) + full-width footnote rail | The **right column** delivers all four engineering truths in a single vertical scan |
| **B — Food Scrap Compost** | 5 sequential stops with wildly unequal durations | **Dual-layer timeline:** a slim **proportional total-time bar** above **5 equal-width numbered stops** (horizontal on desktop/landscape; vertical spine on portrait PDF/mobile) | Total end-to-end duration, *where the time actually goes*, and the physical transformation |

---

### Brief A: Cold-Climate Heat Pump Myths

**Choose an asymmetric 2-column split-row layout (4 stacked rows), not a 2×2 card grid.**
A 2×2 grid looks tidy on a poster, but it forces readers to zigzag across rows and gives myths the same box footprint as truths. Stacking four paired rows gives you a single vertical scan line down the *Reality* column—someone who reads only the bolded right-hand headlines still leaves with all four facts—and collapses cleanly into `Myth → Reality` blocks on mobile.

```text
┌──────────────────────────────────────────────────────────────────────┐
│ TAKEAWAY HEADLINE (state the conclusion, not just the topic)         │
│ "Cold-climate heat pumps heat reliably well below freezing."         │
│ Subhead: Four common myths paired with plain-English engineering.    │
├────────────────────────────┬─────────────────────────────────────────┤
│ COMMON MYTH (muted)        │ ENGINEERING REALITY (dominant)          │
├────────────────────────────┼─────────────────────────────────────────┤
│ × "They stop working..."   │ → Bold 6–10 word verdict [1]            │
│   quiet gray tint,         │   1–2 short plain-language lines        │
│   smaller/lighter type     │   explaining the mechanism (+ tiny      │
│                            │   optional stat or temp marker)         │
├────────────────────────────┼─────────────────────────────────────────┤
│ × Myth 2                   │ → Bold 6–10 word verdict [2]  ...       │
├────────────────────────────┼─────────────────────────────────────────┤
│ × Myth 3                   │ → Bold 6–10 word verdict [3]  ...       │
├────────────────────────────┼─────────────────────────────────────────┤
│ × Myth 4                   │ → Bold 6–10 word verdict [4]  ...       │
├────────────────────────────┴─────────────────────────────────────────┤
│ Sources: [1] ...   [2] ...   [3] ...   [4] ...  (quiet footer band)  │
│ Next step: Check city heat-pump rebates & approved installers →      │
└──────────────────────────────────────────────────────────────────────┘
```

**How to organize it for instant scanning:**
- **Make the myth visually recessive (avoid the backfire effect).** Readers remember whatever is biggest and boldest. Never put a false myth in heavy display type. Set *Myth* in smaller, lighter-weight text on a soft neutral tint with a muted `×` label, and give *Reality* ~55–60% of the width, darker contrast, larger bold verdict type, and higher visual weight.
- **Give every Reality a two-tier structure.** First line = a short verdict sentence (e.g., *"Rated output holds down to sub-freezing temps."*). Below it = 1–2 crisp lines explaining *why* in plain engineering terms (cap each row at ~25–35 words and ~55–65 characters per line). Optional micro-visuals—like a tiny temperature marker or comparison tick—help anchor numbers without cluttering the row.
- **Keep citations inline as superscripts, not inside the columns.** Place `[1]`–`[4]` immediately beside the claim they support, then collect all four full citations in one compact, smaller-type footnote strip across the bottom. That preserves credibility without breaking horizontal scan rhythm.
- **Order the 4 rows by resident decision order**, not randomly—typically: (1) cold-weather capability, (2) operating cost / backup heat, (3) comfort, noise, or home retrofit fit, and (4) grid reliability or emissions.
- **Separate rows with whitespace and hairline rules, not heavy borders.** A subtle tint on the left *Myth* column plus thin horizontal dividers between rows groups each pair cleanly without a boxed-in grid.
- **When to consider a 2×2 grid instead:** Only if the explainer lives primarily as a square social graphic or crowded wall flyer. Even then, keep *Myth* muted and small at the top of each quadrant and let *Reality* dominate the space.

---

### Brief B: Food Scraps to Finished Compost (5 Stops)

**Choose a dual-layer timeline: a proportional time bar on top + 5 equal-width stepped stops below.**
Composting durations are heavily skewed (hours or days in the kitchen and truck vs. weeks in active piles and curing). If you draw the five steps *literally* to time scale, Stops 1–3 vanish into unreadable slivers. Decoupling the **time overview** from the **step cards** solves both problems at once.

```text
┌──────────────────────────────────────────────────────────────────────┐
│ HEADLINE + TOTAL DURATION (don't make readers add up 5 badges)       │
│ "From countertop bin to finished compost in ~10–14 weeks"*           │
│                                                                      │
│ WHERE THE TIME GOES (proportional bar — illustrative durations)      │
│ [1][2][3][==== 4. Active heat ====][====== 5. Curing & screen =====] │
│  days      3–6 wks                  4–8 wks                          │
├──────────────────────────────────────────────────────────────────────┤
│ ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐ │
│ │ 01       │→ │ 02       │→ │ 03       │→ │ 04       │→ │ 05       │ │
│ │ 3–7 days │  │ ~1 day   │  │ 1–2 days │  │ 3–6 wks  │  │ 4–8 wks  │ │
│ │ [icon]   │  │ [icon]   │  │ [icon]   │  │ [icon]   │  │ [icon]   │ │
│ │ Kitchen  │  │ Curbside │  │ Sort &   │  │ Active   │  │ Cure &   │ │
│ │ bin      │  │ pickup   │  │ shred    │  │ compost  │  │ screen   │ │
│ │ 1–2 line │  │ 1–2 line │  │ 1–2 line │  │ 1–2 line │  │ 1–2 line │ │
│ │ summary  │  │ summary  │  │ summary  │  │ summary  │  │ summary  │ │
│ └──────────┘  └──────────┘  └──────────┘  └──────────┘  └──────────┘ │
│ ── Your home & pickup ───   ─────── Municipal facility ────────────  │
├──────────────────────────────────────────────────────────────────────┤
│ Payoff: Returned to local parks & gardens →   CTA: Request a bin →   │
│ *Illustrative ranges; actual timing varies by season & facility.     │
└──────────────────────────────────────────────────────────────────────┘
```

**How to organize it for instant scanning:**
- **Anchor the total time in the headline.** Put the end-to-end range right at the top (e.g., *"~10–14 weeks from countertop to finished soil"*, using your facility's actual numbers) so readers immediately understand the big picture without doing mental math.
- **Show the skew visually in the proportional bar.** Place a slim segmented bar directly beneath the headline, giving tiny stops (`1`–`3`) a readable minimum label/tick and shading active biological steps darker than transit steps. One glance reveals that *transit is brief; biology takes the time.*
- **Lock all 5 stops into identical horizontal slots.** Use the exact same vertical order inside every stop:
  1. **Sequence node** (`01` → `05`) connected by one unbroken directional track/arrow.
  2. **Duration pill** at the *same vertical position* on every stop (tabular numerals + unit), so a reader can sweep straight across and compare timings.
  3. **Simple progressive illustration** showing physical change (scraps → cart/truck → shredded pile → steaming mound → sifted dark soil). Even without reading, the eye grasps the transformation.
  4. **Short verb-based title + 1 plain-language line** (~12–20 words max). Add a single compact "Your role" tip on Stop 1 only (e.g., *"No produce stickers or plastic liners"*), since that is the stage residents control.
- **Chunk the 5 stops into 2–3 phase brackets** along the bottom rule (e.g., *Home & pickup* [1–2] vs. *Municipal facility* [3–5]) to reduce cognitive load.
- **Close the loop visually.** End Stop 5 with the real-world payoff (*"Back in city parks & gardens"*) and one resident action link (bin request, pickup schedule, or accepted-items guide).
- **Orientation switch for portrait PDF or mobile:** If the explainer is primarily a portrait 8.5×11" handout (or a narrow web column under ~900px), switch the 5 stops from a horizontal strip to a **vertical left-rail stepped timeline**—node, connecting line, and duration pill aligned down the left rail; title, icon, and 1–2 lines to the right—while keeping the proportional duration bar across the top. Avoid an S-curve "snake" path; reversing left-to-right reading direction slows scanning and breaks duration alignment.

---

### Shared System & Scanning Guardrails

- **Visual cohesion without identical layouts:** Reuse the city site's typography, page max-width (~960–1100px on web), quiet source-footer styling, and primary brand accent across both pages. Use neutral-gray vs. bold-accent contrast—**not red vs. green alone**—so Myth/Reality distinctions and proportional bar segments stay clear for colorblind readers and in black-and-white print.
- **One primary action per page:** End Brief A with a heat-pump next step (rebates/sizing check) and Brief B with a composting next step (bin/schedule/accepted-items list), visually separated from the footnotes or method note so the closing takeaway stays unambiguous.
