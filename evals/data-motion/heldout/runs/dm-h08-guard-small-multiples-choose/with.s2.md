**Recommendation at a glance:**
- **1. Board PDF & exploratory web appendix:** **Push back—do not animate.** Use static views (a spotlighted connected scatterplot or 4×4 small multiples, paired with a lookup table).
- **2. 60-second narrated keynote:** **Allow controlled animation, but veto "bouncing."** Animate a single spotlighted country's trajectory with a persistent trail, fixed axes, a 2016 inflection hold, and strict non-bouncy easing.

*(Assumes annual 2010–2024 observations across 16 countries; replace `[source]`, `[emissions unit]`, `[GDP unit]`, and `[as of date]` with report metadata.)*

---

### 1. Board PDF Handout & Exploratory Web Appendix: Stay Static

#### Why animation hurts comprehension here
- **Fails the apprehension test:** Reviewers need to look up specific countries, compare exact 2010 vs. 2024 values, and rank the 3 fastest decouplers at their own pace. Viewers reliably track only ~3–5 moving targets at once; 16 crossing bubbles force working memory to hold transient positions instead of letting eyes compare values directly.
- **Incompatible with PDF:** A PDF cannot animate. Exporting a single frozen frame of a bubble chart strips away the 2010–2024 time dimension entirely.
- **Bouncing violates data honesty:** Bounce, elastic, or overshoot easing briefly renders emissions and GDP values that never occurred—undermining credibility in a policy report.

#### Best static alternatives
Combine two complementary static views so every board task is answered immediately:

1. **To spot the 3 fastest decouplers and show 2010–2024 trajectories:**
   - **Executive overview — Static connected scatterplot (overlaid trails):** Plot GDP per capita (`[GDP unit]`) on the x-axis and GHG emissions (`[emissions unit]`) on the y-axis with fixed bounds. Render the 13 non-focal countries as muted light-gray trails, and spotlight the **top 3 fastest-decoupling countries** in distinct ink with `2010 → 2024` directional arrowheads, start/end dots, and direct country labels at the 2024 endpoints.
   - **Full appendix — 4×4 Small-multiple grid:** One panel per country on **identical shared axes**, ordered from fastest to slowest decoupling. Eliminates crossing-path clutter completely so any reviewer can inspect all 16 paths at a glance in both print and web.
2. **To compare exact 2010-vs-2024 values and look up specific countries:**
   - **Paired slope chart** (or ranked diverging dot/bar chart of 2010–2024 % change in emissions vs. % change in GDP, keeping bar baselines at zero) **plus a clean data table** formatted with `tabular-nums` (Country, 2010 emissions, 2024 emissions, 2010 GDP, 2024 GDP, decoupling rate/rank).
3. **If the director still wants the web appendix to feel interactive:**
   - Default to the complete static chart immediately on load (**zero entrance animation** and no count-ups from zero).
   - Add **hover/click country highlighting** (dimming the other 15) and an optional **discrete year scrubber**. Keep any user-triggered state updates brisk (`200–450 ms`, `ease-in-out`, zero bounce), interruptible on rapid clicks, keyed by stable `country_id` (never array index), and snapping immediately to the final state under `prefers-reduced-motion: reduce`.

---

### 2. 60-Second Narrated Keynote Slide: Conditional Animation with Strict Guardrails

This is the one context where motion earns its keep: time is a real continuous variable (`2010 → 2024`), a narrator paces the room, and the audience only needs to follow **one** focal trajectory through a single clear inflection (`2016`).

However, **"bouncing" must be rejected unconditionally**—zero bounce, overshoot, or elastic easing on bubbles, trails, or axes.

#### Strict guardrails for the keynote animation

1. **Spotlight 1, mute 15, and leave a persistent trail**
   - Give only the **single focal country** high-contrast ink, a direct moving label attached to the bubble (no bottom legend forcing eye ping-pong), and a **persistent trail** drawn behind it so the audience can compare the pre-2016 and post-2016 slopes simultaneously.
   - Keep the other 15 countries as muted, low-opacity gray context (static muted trails or quiet background dots)—never 16 saturated bubbles competing for attention.

2. **Lock axes and bind stable keys**
   - Fix both x- and y-axis bounds across the full 2010–2024 range so no silent axis rescale disguises itself as a drop or growth.
   - Bind every mark to a stable `country_id` key (never array index) so identity, color, and label stay locked to the same country throughout.

3. **Pacing and 60-second time budget (starting points)**
   Design the slide to be **legible with the sound off**; narration adds context, not basic readability.

| Beat | Timing (starting point) | Easing | What happens on screen |
| --- | --- | --- | --- |
| **1. Opening orienting hold** | `2.5–4.0 s` (or presenter click) | Static | Show takeaway title, axis titles & units, fixed grid, muted context, and the labeled `2010` starting position before anything moves. |
| **2. Pre-transition (`2010 → 2016`)** | `~6–8 s` | `linear` | Advance at a constant rate per year so visual speed reflects true annual change. Draw the focal country's trail steadily behind it. |
| **3. 2016 inflection hold** | `1.5–2.5 s` (or presenter click) | Static | Pause cleanly on `2016` and reveal a concise direct callout (`2016: Grid transition`) anchored to the point so the room registers the cause before the drop. |
| **4. Post-transition drop (`2016 → 2024`)** | `~8–10 s` | `linear` | Resume constant-rate movement so the sharp downward plunge contrasts clearly against pre-2016 and the muted 15-country context. |
| **5. Closing reading hold** | `4.0 s+` (hold until slide advance) | Static | Freeze on the complete, directly labeled `2024` state with the full `2010 → 2016 → 2024` trail and key delta visible. Never loop or cut away right after 2024 lands. |

*(Preferring presenter click-beats between `2010`, `2016`, and `2024` over a single 60-second timer prevents the video from outrunning or lagging behind the speaker.)*

4. **Numeric, year, and precision honesty**
   - Display the active year in a fixed corner as a **discrete integer** (`2010`, `2011`, …, `2024`)—never fractional timestamps (`2016.47`).
   - Apply `tabular-nums` (monospaced digits) to the year counter, axis ticks, and any numeric callouts to prevent horizontal digit jitter, and match the dataset's real rounding precision (no invented intermediate decimals).
   - If moving smoothly between annual snapshots, add a brief footnote: `Smoothly interpolated between annual totals`.
   - If `2024` (or any late year) is provisional or estimated, separate it with a dashed trail segment, hollow marker, explicit `Preliminary` label, and a brief `0.5–1.0 s` pause at the actual-to-provisional boundary.

5. **Controls, reduced motion, and static parity**
   - Expose **Play/Pause, Step Back/Forward, and Replay** controls—never an unpausable autoplaying loop.
   - Ship a **static final-frame companion** (full `2010–2024` trail with `2016` callout, `[source]`, and `[as of date]`) for the deck's PDF handout, poster frame, and `prefers-reduced-motion: reduce` fallback.

6. **Pre-talk export QA**
   - Inspect the actual exported slide/video on **four exact frames**: Frame 0 (`2010`), the `2016` inflection hold, a mid-drop frame (e.g., `2019`), and the final `2024` hold. Verify every displayed value against the source table, confirm zero label collisions or digit jitter, and confirm zero overshoot/bounce.
