**Assumptions:** Standalone silent-first `30.0 s` video export (web embed + social feeds) covering `12` annual snapshots (`[Year 1]`–`[Year 12]`) across `18` municipal rail networks in `[unit, e.g., millions of annual rides]`, with `[source]` and `[as of date]` supplied at production. All durations and thresholds below are **starting points**.

---

### 1. Visible Rows & Entry/Exit Choreography

- **Row cap:** Show **Top 8** rows (starting point: `5–10`; use **8** for social/mobile legibility or **10** for wide web embeds). Never cram all 18 cities onto one frame.
- **Scope disclosure:** State `Top 8 of 18 tracked networks` (or `Top 10 of 18`) in the subtitle so viewers know the frame is a top-N window, not the full dataset.
- **Boundary transitions (bound to `city_id`):**
  - **Entering row** (climbs from rank 9–18 into the visible window): slide smoothly up across the bottom boundary while fading `opacity 0 → 1` over `180–280 ms` (`ease-out`, zero overshoot).
  - **Exiting row** (drops below rank 8): slide smoothly down across the bottom boundary while fading `opacity 1 → 0` over `150–220 ms` (`ease-in`, slightly faster than enter so departing bars clear cleanly).

---

### 2. Identity Constancy Across 12 Years

- **Stable domain key:** Bind every bar, direct label, counter, and optional icon/tag to a stable `city_id` (or `network_id`)—**never** by array index or rank slot. A network that drops out of the top 8 and later re-enters must keep its exact `city_id`, color, and label.
- **Direct labels, no color legend:** Attach each network's name directly to its bar (inside or flush-left of the bar) so viewers never bounce to a separate legend while bars move.
- **Restrained color hierarchy:** Do not assign 18 bright competing hues. Reserve **2–3 strong accent colors** for the focal contenders (`[Incumbent #1]`, `[Year-8 Challenger]`, and optionally a `#3` contender); render all other networks in calm neutral or low-saturation regional tones. Pair color with direct labels and rank numerals so identity never relies on color alone.
- **Zero bounce or overshoot:** Forbid elastic, spring, or bounce easing on bar lengths, y-positions, or axis ticks (overshoot briefly displays ridership values that never occurred).

---

### 3. 30-Second Time Budget, Year-8 Overtake & Ending

Allocate reading holds first, then distribute the `11` annual transitions (`[Year 1]` → `[Year 12]`) evenly across the remaining runtime using a **`linear`** time base so bar velocity reflects true rate of change:

| Segment | Timestamp | Duration (start) | Behavior |
| --- | --- | --- | --- |
| **Opening orienting hold** | `00:00.0–00:02.0` | `2.0 s` (`1.5–2.5 s`) | Freeze on `[Year 1]` with headline/title, `[unit]`, `0`-anchored x-axis, and initial top-8 ranking fully legible before any motion starts. |
| **Years 1 → 8 progression** | `00:02.0–00:16.7` | `14.7 s` (`7 × 2.1 s/yr`) | Advance steadily (`linear` time progression) across 7 annual intervals. |
| **Year-8 overtake hold** | `00:16.7–00:18.1` | `1.4 s` (`1.0–1.5 s`) | Freeze on the exact measured `[Year 8]` state once `[Challenger]` settles into `#1`. Show a concise 2–5 word direct callout anchored to `#1` (e.g., `[Challenger] takes #1 ([Year 8])`) and gently dim rows `#3–#8` slightly without erasing them. |
| **Years 8 → 12 progression** | `00:18.1–00:26.5` | `8.4 s` (`4 × 2.1 s/yr`) | Resume steady progression (`linear` time base) across the final 4 annual intervals; fade out the Year-8 callout cleanly as `[Year 9]` begins (`200 ms`, `ease-in`). |
| **Closing reading hold** | `00:26.5–00:30.0` | `3.5 s` (`2.5–4.0 s`) | Freeze on the complete, cleanly labeled `[Year 12]` final ranking with final values, `[unit]`, `[source]`, and `[as of date]`. |

- **Ending discipline:** Keep the finished `[Year 12]` chart on screen for the entire `3.5 s` closing hold. Never cut to a blank logo card or end slate within `0.3–0.5 s` of the final values landing; place a subtle Railspan Review wordmark in the persistent header/footer instead.
- **If `[Year 12]` is preliminary or projected:** Separate it visually (muted/hatched fill + explicit `Preliminary` or `Projected` label) and add a `0.5–0.8 s` pause at the `[Year 11]` → `[Year 12]` boundary (trims per-year pace to `~2.04 s/yr`).

---

### 4. Rank-Swap Pacing & Zero-Based Axis Honesty

- **Swap timing:** Vertical rank exchanges run **`300–450 ms`** (starting range `250–500 ms`) with **`ease-in-out`** and zero overshoot.
- **Layering & legibility:** During a swap, layer the **rising bar briefly above** the falling bar with a subtle `1–2 px` background-colored halo/stroke so crossing bars and labels stay distinct.
- **Anti-jitter discipline:** Use deterministic tie-breaking (e.g., prior-year rank, then `city_id`) and strictly annual source snapshots—never inject noisy sub-year fluctuations that cause bars to ping-pong back and forth across a rank line.
- **Zero-based x-axis & smooth rescaling:** Keep all horizontal bars anchored at **`0`** for the entire clip. As the `#1` network grows or shrinks, rescale the x-axis smoothly and continuously (no abrupt jumps, no bounce) with clean vertical gridlines and round tick labels sliding across the plot so viewers perceive the scale shift rather than mistaking a surging leader for shrinking followers.

---

### 5. Counters, Period Labels & Honest Interpolation

- **Discrete period indicator:** Display the active year prominently in a fixed corner (e.g., bottom-right, inside social safe margins) in **discrete annual units** (`[Year 1]`, `[Year 2]`, …, `[Year 12]`)—never fractional timestamps like `2018.63`. Switch cleanly at each annual boundary.
- **Tabular figures & precision:** Apply `font-variant-numeric: tabular-nums` (monospace numerals) to all bar-end counters, axis ticks, and the year readout so digits hold fixed horizontal columns with zero sideways jitter. Match the dataset's real rounding precision (e.g., whole millions or one decimal place matching `[unit]`)—never flash invented extra decimal places mid-transition.
- **Discrete rank badges:** Switch ordinal rank labels (`#1`, `#2`, …) cleanly at the exact crossing threshold or settled slot; never cross-fade or display duplicate `#1` badges.
- **Interpolation disclosure:** If bar lengths and counters interpolate smoothly between annual totals to avoid jerky jumps, include a plain-language footer note (`Smoothly interpolated between annual totals`) and anchor the Year-8 overtake hold and callout strictly to the actual measured `[Year 8]` snapshot.

---

### 6. Compact Handoff Spec

| Stage / Beat | Target & Key | Change (`from → to`) | Duration (start) | Easing | Hold | Reduced motion |
| --- | --- | --- | --- | --- | --- | --- |
| Opening frame | Full chart (`city_id`) | Static `[Year 1]` state | `0 ms` | — | `2.0 s` | Skip to static `[Year 12]` |
| Annual progression | Bar lengths + counters (`city_id`) | `[Year t] → [Year t+1]` | `2.1 s / yr` | `linear` | `0 ms` | Static `[Year 12]` |
| Rank swap | Swapping rows (`city_id`) | `translateY` to new rank slot; rising z-index on top | `350 ms` | `ease-in-out` | `0 ms` | Instant final rank |
| Row enter / exit | Boundary rows (`city_id`) | `translateY` + `opacity` across bottom edge | Enter `220 ms` / Exit `180 ms` | Enter `ease-out` / Exit `ease-in` | `0 ms` | Static `[Year 12]` top-8 |
| X-axis rescale | Gridlines + `tabular-nums` ticks | Continuous `0..max` domain update | Continuous with leader | `linear` (zero bounce) | `0 ms` | Static `[Year 12]` scale |
| Year-8 overtake | `#1`/`#2` + callout (`city_id`) | Freeze `[Year 8]`, fade callout in (`200 ms`), dim `#3–#8` | `200 ms` in/out | `ease-out` / `ease-in` | `1.4 s` | Static callout / subtitle note |
| Closing frame | Full `[Year 12]` chart + credits | Static final ranked state | `0 ms` | — | `3.5 s` | Default resting view |

---

### 7. Reduced-Motion & Accessible Fallback

- **Poster frame:** Ship a high-contrast static poster frame showing the complete, labeled **`[Year 12]` final ranking** (never a blank frame or mid-transition blur).
- **Web playback controls:** Because the clip runs longer than `~5 s`, expose keyboard-accessible **Play / Pause**, **Scrub bar** (with a visible marker or chapter tick at `[Year 8]`), and **Replay** controls. Never rely on unpausable autoplay.
- **`prefers-reduced-motion: reduce`:** Suppress autoplay and display the static **`[Year 12]` final ranked chart** by default (with the Year-8 overtake stated in the subtitle or annotation), while keeping the Play button active for users who choose to watch.
- **Non-motion parity (web embed):** Pair the video with:
  1. A concise plain-language takeaway naming the Year-8 overtake, final `#1`, and 12-year range.
  2. A static companion visual (final ranked bar chart or 12-year bump chart) and an accessible/expandable **full 18-city data table** across all 12 years so readers can inspect exact figures, including networks ranked 9–18.
- **Social feed fallback:** Put the plain-language takeaway (Year-8 overtake + final top 3 with exact `[unit]` figures) in the post copy and alt text, and link to the Railspan Review article hosting the static chart and 18-city table.
- **Assistive-technology hygiene:** Give the player an accessible label summarizing the chart, mark decorative motion layers `aria-hidden="true"`, and never emit `aria-live` updates on animation frames.

---

### 8. Pre-Ship & Export QA Checklist

Inspect the **actual exported MP4/WebM files** (both web and social aspect ratios, sound muted) on these exact frames:

1. **Poster & Frame 0 (`00:00.0`):** Clear title, `[unit]`, `Top 8 of 18` scope note, `0` baseline, crisp contrast, zero blank canvas, and zero text clipped by social-platform UI overlays (bottom/right safe margins).
2. **Mid-transition frame (during a rank swap + boundary entry/exit):** Confirm `tabular-nums` alignment (zero horizontal digit jitter), no invented intermediate decimals, rising bar cleanly layered above falling bar, zero colliding labels, intact `city_id` color/label constancy, and `0` baseline preserved.
3. **Year-8 overtake hold (`00:16.7–00:18.1`):** Pause on the frame and verify that the discrete `[Year 8]` label, `#1`/`#2` rank order, bar-end counters, and callout copy match the raw source table to the exact unit and digit.
4. **Final hold frame (`00:26.5–00:30.0`):** Confirm all `[Year 12]` values, rank order, `[unit]`, `[source]`, `[as of date]`, and interpolation footnote match the source table, sit inside safe margins, and hold for the full `3.5 s` without cutting early.
5. **Embed, controls & reduced motion:** With `prefers-reduced-motion: reduce` enabled, confirm no autoplay and that the static `[Year 12]` chart, takeaway, and full 18-city table render immediately; verify keyboard navigation of Play/Pause/Scrub/Replay and mobile-width legibility.
