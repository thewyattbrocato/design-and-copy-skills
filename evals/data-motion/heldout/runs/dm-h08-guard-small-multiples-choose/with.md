### Bottom-Line Recommendation

* **Kill "bouncing" in both places.** Bounce, overshoot, or elastic easing on quantitative marks briefly plots emissions and GDP values that never occurred.
* **Context 1 (Board PDF & Exploratory Web Appendix): Do not animate.** Use static **small multiples** paired with a **ranked decoupling summary and lookup table**.
* **Context 2 (60-Second Narrated Keynote): Conditional yes to animation**, provided you drop the bounce, spotlight **only the one focal country**, leave a persistent trail, lock the axes, and build in explicit reading holds and presenter controls.

---

### 1. Self-Paced Board PDF & Exploratory Web Appendix — Reject Animation

#### Why an animated bubble chart hurts comprehension here
* **Fails the apprehension test:** Reviewers cannot track 16 simultaneous crossing trajectories in working memory, let alone judge which 3 moved down-and-right fastest.
* **Blocks exact lookup and comparison:** Animation hides 2010 values as soon as 2024 arrives, forcing reviewers to scrub back and forth to compare endpoints or check a single country.
* **Breaks in PDF:** A static export of a bubble chart freezes one arbitrary year (or collapses into an unreadable tangle of 16 overlapping circles), destroying the 2010–2024 story.

#### Recommended static alternatives
1. **Small multiples (primary view):** A **4×4 grid** (one small panel per country, shared fixed axes) showing either a **connected scatterplot** (GDP per capita vs. GHG emissions, with a directional trail from `2010` to `2024`) or **indexed dual-line charts** (`2010 = 100` for both metrics).
   * **Order by decoupling speed** so the **top 3 fastest decouplers** sit first and are highlighted in accent ink, while the remaining 13 stay in muted neutral.
   * Directly label `2010` and `2024` endpoints on each panel—no legend ping-pong.
2. **Ranked summary + exact lookup table (companion view):**
   * Add a compact **slope chart or paired dot/bar chart** ranking all 16 countries by net emissions drop vs. GDP gain (`2010 → 2024`) so the top 3 decouplers are unmistakable in two seconds.
   * Pair it with a **compact data table** formatted with `tabular-nums` (sortable/searchable in the web appendix; printed cleanly in the PDF) for exact `2010`, `2024`, and `% change` lookup per country.
3. **If the web appendix adds interactive filtering or sorting:** Render immediately on load with **zero entrance animation**. Keep filter/sort transitions brisk (`200–500 ms`, `ease-out` or `ease-in-out`, zero bounce), interruptible on rapid clicks, and snapping instantly under `prefers-reduced-motion: reduce`.

---

### 2. 60-Second Narrated Keynote Slide — Conditional Yes, with Strict Guardrails

Here, motion earns its keep: movement maps directly to time passing (`2010 → 2024`), and a live narrator guides the room through a single dramatic inflection (the post-2016 grid transition). Use it **only** under these guardrails (all durations are starting points):

#### Data honesty & visual discipline
* **Zero bounce or overshoot:** Use **`linear` easing** across equal annual intervals so the bubble's speed honestly reflects the true rate of emissions drop and GDP growth.
* **Spotlight 1, mute 15:** Render the focal country in high-contrast accent ink with a direct moving label; drop the other 15 European countries to low-contrast muted gray context (static faint reference dots or muted background) so competing paths do not hijack attention. Pair color with stroke weight/marker size so it never relies on color alone.
* **Leave a persistent trail:** Draw the focal country's connected path behind the bubble with pinned year markers at `2010`, `2016`, and `2024` so the audience can compare the pre- and post-2016 trajectory at a glance without relying on memory.
* **Lock both axes from frame 0:** Fix the X (GDP per capita, `[unit]`) and Y (GHG emissions, `[unit]`) domains across the full `2010–2024` range before playback starts. Never rescale mid-animation (a scale shift can masquerade as a steeper emissions drop). Label units, source (`[source]`), and axis bounds clearly.
* **Stable keys & honest counters:** Bind every country mark by a stable domain key (e.g., ISO country code, never array index). Show the active year in a fixed corner as a discrete integer (`2010`, `2016`, `2024`—never `2016.42`) using `tabular-nums` matching source precision. If smoothly interpolating between annual data points, add a brief footnote (`Smoothly interpolated between annual totals`) and anchor all callouts to measured years.

#### 60-second pacing & silent-first legibility
Design the slide so it reads cleanly even with the sound off; narration adds context, while titles, units, and inline callouts carry the finding.

| Beat | Starting duration | What happens on screen |
| --- | --- | --- |
| **1. Opening orienting hold** | `2–3 s` | Show headline takeaway, fixed axes, units, muted 15-country context, and focal country pinned at `2010`. |
| **2. Pre-transition (`2010 → 2016`)** | `10–14 s` | Steady `linear` progression establishing the pre-transition baseline, leaving a trail. |
| **3. 2016 inflection hold** | `4–8 s` *(or click-paused)* | Pause on `2016` with a crisp 2–5 word inline callout (`2016 grid transition`) and exact `2016` values while the presenter explains the policy shift. |
| **4. Post-transition (`2016 → 2024`)** | `15–20 s` | Steady `linear` progression tracing the sharp downward-right decoupling drop. |
| **5. Closing reading hold** | `10–15 s` *(hold until next click)* | Freeze on the complete, directly labeled `2010–2024` trail with `2010`, `2016`, and `2024` figures visible. Never cut away a fraction of a second after `2024` lands. |

#### Controls, reduced motion, and pre-ship QA
* **Presenter control:** Never trap the speaker in an unpausable 60-second autoplay loop. Expose **Play/Pause, Replay, and Scrub/Step** controls—or better yet, split the animation into **click-triggered beats** (`2010` start → click to `2016` hold → click to `2024` finish) so the presenter controls pacing if they ad-lib.
* **Static companion & reduced motion:** Ship a **complete static final-frame slide** (the finished annotated trail plus a one-line takeaway and underlying data table/appendix link) as the default for PDF deck exports, `prefers-reduced-motion: reduce`, and AV fallback.
* **Frame-by-frame QA before the talk:** Inspect the exported clip on **frame 0**, the **2016 inflection frame**, at least one **mid-transition frame**, and the **final 2024 frame** against the raw source table to verify exact digits, zero label collisions, no horizontal digit jitter, and no invented intermediate decimals.
