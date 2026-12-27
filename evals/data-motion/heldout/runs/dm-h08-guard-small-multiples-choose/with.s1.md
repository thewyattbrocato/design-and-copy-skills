### Bottom Line

- **Board PDF handout & exploratory web appendix:** **Do not animate.** Push back on the bouncing-bubble chart—it actively undermines exact lookup, 2010-vs-2024 comparison, and ranking, and breaks in PDF. Use a **static small-multiples grid or highlighted connected scatterplot (trails)** paired with a **companion data table**.
- **60-second narrated keynote slide:** **Animate selectively—with zero bounce and strict guardrails.** A narrated walkthrough of a single country's post-2016 drop is the one case where motion earns its keep, provided it spotlights **1 country**, mutes the other 15, leaves a persistent trail, holds at 2016, and freezes cleanly on the final frame.

---

### 1. Board PDF Handout & Exploratory Web Appendix — Stay Static

#### Why to push back
- **Fails comprehension for 16 countries:** Sixteen simultaneously moving bubbles create crossing trajectories that overload working memory. Reviewers cannot compare 2010 and 2024 positions when earlier years vanish as the animation plays.
- **Wrong for the reviewer's tasks:** Self-paced lookup of specific countries, exact start-vs-end value comparison, and identifying the top 3 decouplers all require side-by-side visual scanning, not watching a timeline play out.
- **Medium mismatch:** A PDF handout cannot animate; flattening a bubble animation into a single frame hides the 14-year trend.
- **"Bouncing" is data-dishonest:** Bounce, elastic, or overshoot easing on quantitative marks briefly displays emissions or GDP levels that never occurred.

#### Best static alternatives
Pair **one primary visual** with a **reference table**:

1. **Best all-around for 16-country lookup + ranking: 4×4 Small Multiples of Connected Trails**
   - One panel per country, **sorted by decoupling speed** (fastest decouplers in the top row, top 3 accented in strong ink; remaining 13 in muted neutral ink).
   - Shared, fixed axes across all 16 panels (GDP per capita on x, GHG emissions on y) with a clear 2010 start dot, directional arrow to the 2024 endpoint, and a small tick/marker at 2016 if relevant.
   - Eliminates bubble overlap and lets board members find any country instantly.
2. **Best compact single-frame option: Highlighted Overlaid Trails (Connected Scatterplot) + Slope/Dumbbell Panel**
   - Put all 16 trails on one plot only if you **accent the top 3 fastest decouplers** (direct endpoint labels + 2010/2024 values) and push the other 13 into faint gray background context.
   - Pair with a **ranked 2010-vs-2024 slope chart or dumbbell plot** (sorted by decoupling rate) so the exact 2010-vs-2024 gap and top-3 ranking read in two seconds.
3. **Required companion: Exact Lookup Table**
   - Columns for Country, 2010 GHG (`[unit]`), 2024 GHG (`[unit]`), 2010 GDP/cap (`[unit]`), 2024 GDP/cap (`[unit]`), % change, and Decoupling Rank, formatted with `tabular-nums` and `[source]`.
4. **Web appendix interactivity (if the director wants "dynamic"):**
   - Render the static view immediately on load (**zero entrance animation**).
   - Add **hover/click focus** to highlight any single country's 2010–2024 trail and exact numbers, plus an optional **manual year scrubber** (never autoplaying). Under `prefers-reduced-motion: reduce`, snap immediately to the selected state.

---

### 2. 60-Second Narrated Keynote Slide — Conditional Animation with Strict Guardrails

Animation works here because the motion maps directly to time passing, the speaker guides attention, and the goal is to make **one** country's post-2016 inflection unmistakable. Enforce these guardrails (durations are starting points):

#### Data honesty & visual discipline
- **Zero bounce or overshoot:** Remove all bounce/elastic easing. Use **`linear` easing across equal annual intervals** (2010–2024) so speed and slope honestly reflect the real rate of change—never speed up or exaggerate the post-2016 drop.
- **Spotlight 1, mute 15:** Render the focal country in high-contrast accent ink and leave a **persistent drawn trail** from 2010 forward so the room can see the full path without relying on memory. Keep the other 15 European countries in low-contrast muted gray context (either subtle muted motion or faint static trails—never 16 saturated competing bubbles).
- **Lock axes from Frame 0:** Fix both axes to the full 2010–2024 range before playback starts. Never auto-rescale mid-clip so a scale shift cannot masquerade as an emissions drop. If bubble area encodes population, scale by area (not radius) and keep the scale constant.
- **Stable keys & direct labels:** Bind every country to a stable key (e.g., ISO code), never array index. Attach the focal country's label directly to its moving bubble (no color-only legend).
- **Honest year and number formatting:** Display the active year as a **discrete integer** (`2010`, `2011`, …, `2024`)—never fractional years like `2016.4`—using `font-variant-numeric: tabular-nums` and matching source precision. If positions interpolate smoothly between annual observations, add a small footnote: `Smoothly interpolated between annual values`.

#### Pacing budget for the 60-second slide (starting points)
| Beat | Timing | What happens on screen |
| --- | --- | --- |
| **1. Orienting hold** | `0–5 s` (min `2 s`) | Static 2010 frame: headline takeaway, fixed axes, units (`[GHG unit]`, `[GDP unit]`), muted peers, and focal country highlighted at 2010. |
| **2. Pre-transition run (2010→2016)** | `5–25 s` | Steady `linear` motion tracing the focal country's 2010–2016 trail (~3 s/year, or paced to speaker). |
| **3. 2016 inflection hold** | `25–30 s` (min `1.5–2.5 s`) | Pause explicitly at **2016** with a crisp direct callout (`2016: Grid transition`) and the 2016 value so the room registers the structural turning point before the drop. |
| **4. Post-transition drop (2016→2024)** | `30–52 s` | Resume steady `linear` motion at the **same time-per-year rate** so the steeper downward trajectory visually proves faster decoupling. |
| **5. Closing reading hold** | `52–60 s` (min `3–4 s`) | Freeze on the complete 2010–2024 trail with labeled 2010, 2016, and 2024 values and `[source]`. Never cut away immediately after 2024 lands. |

#### Presenter control, accessibility & QA
- **Click-to-advance beats over blind autoplay:** Split the 60-second animation into **3 presenter-triggered beats** (1. Reveal 2010 → 2. Play to 2016 pause → 3. Play 2016 to 2024 finish) or expose Play/Pause/Scrub controls so the speaker never has to race an unpausable clip.
- **Silent-first & reduced-motion fallback:** Ensure the slide is legible with the sound off (takeaway title, 2016 callout, endpoint values). Ship the **final frozen frame** (complete 2010–2024 trail + 2016 callout + key values) as the static handout/PDF slide and reduced-motion poster.
- **Export QA before presenting:** Inspect the actual exported slide/video on **Frame 0 (2010)**, the **2016 inflection frame**, one **mid-transition frame** (verify zero digit jitter, label collisions, or bogus decimals), and the **final 2024 hold frame** directly against the source table.
