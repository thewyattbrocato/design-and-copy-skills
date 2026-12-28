*Assumptions: Silent-first standalone export (`30.0 s`) embedded on Railspan Review's web article and distributed in muted social feeds, honoring `prefers-reduced-motion`; unknown dataset specifics are marked with bracketed placeholders (`[Year 1]`, `[unit]`, `[source]`, etc.). All durations and thresholds below are starting points.*

---

## 1. Visible Rows & Boundary Behavior

- **Visible row cap:** Show **Top 8 rows** for mobile/social aspect ratios (`4:5`, `1:1`, or `9:16`) and **Top 10 rows maximum** for wide desktop embeds (`16:9`). Never cram all 18 cities onto one frame.
- **Scope note:** Include a subtle persistent subtitle or footer note (`Showing top 8 of 18 networks` or `Top 10 of 18`) so viewers know the frame is a top-N slice.
- **Boundary entrances and exits:**
  - **Exiting row (drops below rank 8/10):** Slide downward across the bottom boundary while fading `opacity 1 → 0` (`150–220 ms`, `ease-in`).
  - **Entering row (climbs into rank 8/10):** Slide upward across the bottom boundary while fading `opacity 0 → 1` (`180–280 ms`, `ease-out`, zero overshoot).
  - Never snap new entrants straight into place or reuse a departing bar's DOM/layer node for an incoming city.

---

## 2. Identity Constancy & Visual Encoding Across 12 Years

- **Stable domain key:** Bind every bar, direct city label, bar-end counter, and optional country/region tag to a stable **`city_id`** across all 12 years—never by array index or rank slot.
- **Persistent identity:** Each city retains one fixed color, label, and tag for the entire clip, including if it exits the top N in one year and re-enters later.
- **Color restraint (avoid 18 competing hues):**
  - Assign strong, distinct, colorblind-safe accent colors to only the **2–3 focal contenders** (`[City B]` the Year-1 leader, `[City A]` the Year-8 overtaker, and at most one other major mover).
  - Group the remaining networks in calm neutral grays or muted regional tones so the eye tracks the lead battle rather than 10 clashing bars.
  - Never rely on color alone: pair fills with direct labels attached to each bar (no separate bottom legend).
- **Zero-based x-axis & honest rescaling:**
  - Anchor all horizontal bars strictly at **`0`** (never truncated, never log-scaled).
  - Rescale the x-axis smoothly and continuously (`linear` tracking, zero bounce/overshoot) as the #1 leader grows, reserving `~10–15%` right-side headroom for bar-end counters.
  - Slide clean, round vertical gridlines and ticks steadily across the plot and cross-fade ticks cleanly at the boundaries so viewers perceive the expanding scale rather than mistaking steady followers for shrinking networks.

---

## 3. 30-Second Pacing & Timeline Budget

Keep annual progression at a uniform `linear` rate (`2.0 s` per annual interval) before and after the Year-8 hold so bar-length velocity reflects real ridership growth rates.

| Segment | Timestamp | Duration (start) | Easing | Job |
| --- | --- | --- | --- | --- |
| **1. Opening orienting hold (`[Year 1]`)** | `0:00.0–0:02.5` | `2.5 s` | Static | Establish headline, unit (`[unit]`), zero-based axis, `[Year 1]` label, and initial top-N ranking before motion starts. |
| **2. Progression (`[Year 1]` → `[Year 8]`)** | `0:02.5–0:16.5` | `14.0 s` (`2.0 s/yr`) | `linear` (time) | Advance smoothly across 7 annual intervals; swap ranks and rescale x-axis continuously. |
| **3. Year-8 #1 overtake hold (`[Year 8]`)** | `0:16.5–0:18.0` | `1.5 s` | Static hold | Pause on measured `[Year 8]` right as `[City A]` settles into #1; display crisp 2–5 word direct callout. |
| **4. Progression (`[Year 8]` → `[Year 12]`)** | `0:18.0–0:26.0` | `8.0 s` (`2.0 s/yr`) | `linear` (time) | Resume at the exact same `2.0 s/yr` pace across the final 4 annual intervals. |
| **5. Closing reading hold (`[Year 12]`)** | `0:26.0–0:30.0` | `4.0 s` | Static | Hold on complete, labeled `[Year 12]` ranking, units, and source attribution so viewers can read the ending. |

- **Zero bounce/overshoot:** Never apply spring, elastic, or overshoot easing to bar lengths, rank positions, or x-axis ticks.
- **If `[Year 12]` (or any late year) is preliminary/projected:** Visually separate it (muted fill or hatched/dashed outline + inline `Preliminary` or `Projected` badge) and insert a `0.5–1.0 s` pause at the boundary before it begins (trimmed proportionally from progression, never from the opening or closing holds).

---

## 4. Rank-Swap Pacing & Anti-Jitter

- **Vertical swap timing:** `250–500 ms` (starting point: **`350 ms`**) with **`ease-in-out`** along the vertical rank slot (`translateY`).
- **Layering consistency:** During any vertical pass, render the **rising bar cleanly above** the falling bar with a thin background-colored stroke/halo (`1–2 px`) so overlapping labels and bars stay legible mid-pass.
- **Anti-jitter discipline:** Because source data is annual, do not allow synthetic mid-year interpolation curves to trigger rapid back-and-forth swaps between near-tied cities. Lock rank crossings to real annual order changes (or require a small separation deadband before swapping).

---

## 5. Handling the Year-8 Overtake & End of Clip

### Year-8 Overtake (`0:16.5–0:18.0`)
- **Anchor to measured data:** Complete the #1/#2 vertical swap right as `[Year 8]` lands, then hold for `1.5 s` on the exact measured `[Year 8]` values—never pause on an interpolated mid-year state.
- **Direct callout:** Place a concise 2–5 word callout pointing directly at `[City A]`'s bar (e.g., `"[City A] overtakes [City B]"` or `"[City A] takes #1 ([brief factual driver])"`).
- **Focus without erasure:** Optionally dim ranks #3–#8/#10 slightly (`~45–60%` opacity, `200 ms`, `ease-out`) during the `1.5 s` hold so the #1/#2 handoff reads instantly with the sound off, then restore full opacity smoothly as `[Year 8] → [Year 9]` resumes.

### End of Clip (`0:26.0–0:30.0`)
- **Full `4.0 s` closing hold:** Freeze on the complete `[Year 12]` state with all visible bar-end counters, unit label, `[Year 12]` badge, and attribution (`Source: [source], [as of date]`).
- **No abrupt logo cut:** Never cut from the final bar settling to a blank Railspan Review end card within `0.3–0.5 s`. Keep the Railspan Review wordmark subtly anchored in a safe corner throughout, or fade in a quiet footer credit while the finished `[Year 12]` chart stays fully visible for the entire `4.0 s` hold.

---

## 6. Counters, Period Labels & Interpolation Honesty

- **Discrete period label:** Place the active year prominently in a fixed corner (typically bottom-right above the source line) in **discrete whole years only** (`[Year 1]` … `[Year 12]`). Switch cleanly at each year boundary—never display fractional timestamps like `2021.48`.
- **Tabular counters:** Format all bar-end counters, x-axis ticks, and the corner year with **`font-variant-numeric: tabular-nums`** (or monospace numerals) so digits hold fixed columns without horizontal jitter.
- **Honest precision:** Match the dataset's true rounding precision (e.g., `[1.42B]` or `[1,420M]` consistently across every frame). Never invent extra decimal places during interpolation.
- **Interpolation footnote:** Because bar lengths interpolate smoothly between discrete annual totals, include a permanent, plain-language footnote: **`Smoothly interpolated between annual totals.`**

---

## 7. Compact Implementation Handoff Spec

| Stage / Beat | Trigger / Time | Target & Key | Change (`from → to`) | Duration (start) | Easing | Hold | Reduced Motion |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Opening state | `0:00.0` | Full chart (`city_id`) | Render `[Year 1]` top N, `0` baseline, units | `0 ms` | Static | `2.5 s` | Replaced by static summary view |
| Annual progression | `0:02.5` & `0:18.0` | Bars + counters (`city_id`), x-axis | Bar width & x-domain (`[Year t] → [Year t+1]`), `tabular-nums` | `2.0 s/yr` | `linear` | `0 ms` | Static final / bump chart |
| Rank swap | On rank cross | Swapping bars (`city_id`) | `translateY` to new slot; rising bar z-index on top | `350 ms` | `ease-in-out` | `0 ms` | Instant final slot |
| Row enter / exit | On top-N boundary cross | Entering / departing bar (`city_id`) | Enter: slide up + `opacity 0→1`; Exit: slide down + `opacity 1→0` | `220 ms` / `180 ms` | `ease-out` / `ease-in` | `0 ms` | N/A (static) |
| Year-8 overtake | `0:16.5` | `#1` callout + ranks `#3+` | Callout `opacity 0→1`; optional `#3+` dim to `50%` | `200 ms` | `ease-out` | `1.5 s` | Annotated inline on static view |
| Closing hold | `0:26.0` | Complete `[Year 12]` frame | Hold final values, units, `[source]`, `[as of date]` | `0 ms` | Static | `4.0 s` | Default resting state |

---

## 8. Export & Pre-Ship QA Checklist

Inspect the **actual exported video file** (MP4/WebM), not only the authoring timeline, on these exact frames:

1. **Poster / Frame 0 (`0:00.0`):** Clear headline, `[unit]`, zero-based x-axis, `[Year 1]` label, readable contrast, zero blank canvas, zero overlapping text.
2. **Mid-transition & swap frame (e.g., `~0:15.8` and an enter/exit frame):** Verify zero horizontal digit jitter (`tabular-nums`), zero invented decimal places, zero colliding direct labels, intact `0` baseline, clean z-order during vertical swap, and no stale/mismatched city labels.
3. **Year-8 overtake hold frame (`0:17.0`):** Pause and check `[City A]` and `[City B]` bar-end values, rank order, `[Year 8]` label, and callout text against the raw source table to the exact digit and unit.
4. **Preliminary/forecast boundary frame (if applicable):** Confirm distinct visual treatment (`Preliminary`/`Projected`) and boundary pause read clearly.
5. **Final hold frame (`0:28.0`):** Verify all `[Year 12]` values match source data, attribution (`[source]`, `[as of date]`) and interpolation footnote are legible, all text sits inside mobile social-feed safe margins (clear of bottom captions and right-hand engagement icons), and the frame holds for the full `4.0 s`.
6. **Muted mobile pass:** Watch the exported file once at `~375 px` width with sound off to confirm the headline, overtake, and ending takeaway are understood on a single viewing.

---

## 9. Reduced-Motion, Playback Controls & Accessible Fallback

- **Web embed playback controls:** Because the clip runs `30 s` (`> 5 s`), never use unpausable autoplay. Ship:
  - A meaningful **static poster frame** (the complete, labeled `[Year 12]` final ranking—never a blank frame or mid-transition blur).
  - Keyboard-accessible **Play / Pause**, **Scrub bar**, and **Replay** controls.
- **`prefers-reduced-motion: reduce` behavior:**
  - Do not autoplay, morph, or render a blank container.
  - Display a **static companion graphic** by default: either the labeled **`[Year 12]` top-10 bar chart** (with a `[Year 1] → [Year 12]` rank-change/delta column) or a **static bump/slope chart** of the top contenders with the Year-8 overtake explicitly annotated. Keep an intentional **Play animation** control available if the user chooses to watch.
- **Universal non-motion parity (web & social):**
  - **Plain-language takeaway:** Place a 2–3 sentence summary directly alongside the web embed and in the social post caption/alt text naming the `[Year 1]` leader, the `[Year 8]` overtake (`[City A]` passing `[City B]` at `[value] [unit]`), and the `[Year 12]` final ranking.
  - **Complete underlying data table:** Provide an accessible, expandable or downloadable table of **all 18 cities across all 12 years** (with units, `[source]`, and `[as of date]`) so readers can inspect exact values and cities ranked `#9–#18` at their own pace.
  - **Assistive-technology hygiene:** Mark decorative motion layers `aria-hidden="true"`; do not fire `aria-live` updates per frame or per year tick.
