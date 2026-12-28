**Assumptions:** Standalone 30.0 s silent-first video export for web embed (16:9) and social feeds (1:1 or 4:5/9:16), annual ridership snapshots across 12 years (`[Year 1]`–`[Year 12]`), 18 municipal rail networks in `[unit, e.g., annual boardings in millions]`, attributed to `[source]` (`[as of date]`), honoring `prefers-reduced-motion: reduce` on the web. All durations and thresholds below are starting points.

---

## 1. Visible Rows & Boundary Behavior

- **Row cap:** Display the **Top 10** networks on 16:9 web embeds (and **Top 8** on narrow 9:16 social crops) out of the 18 tracked cities. Never cram all 18 rows onto one frame.
- **Scope label:** State the subset visibly in the subtitle or footer throughout: `Top 10 of 18 tracked municipal rail networks` (or `Top 8 of 18`).
- **Entering and departing rows:**
  - **Entry (crossing into the top 10):** Slide upward from just below the bottom slot boundary while fading `opacity 0 → 1` over `220–280 ms` (`ease-out`, zero overshoot).
  - **Exit (dropping out of the top 10):** Slide downward past the bottom boundary while fading `opacity 1 → 0` over `180–220 ms` (`ease-in`).
  - Clip cleanly at the plot bottom edge so exiting bars do not collide with the source footer.

---

## 2. Identity Constancy & Visual Hierarchy Across 12 Years

- **Stable domain key:** Bind every bar, rank label, city/network label, and value counter to a permanent `network_id`—never array index. If a city drops out in Year 4 and re-enters in Year 10, it returns with the exact same key, color, and label.
- **Attached identity cues:** Keep each network's fill color, direct label, and optional concise city/country tag attached to the bar itself (no color-only bottom legend that forces eye ping-pong while rows move).
- **Color discipline & spotlighting:**
  - Do not assign 18 competing bright hues.
  - Reserve **2 high-contrast accent colors** for the Year-8 overtake contenders (`[Incumbent #1]` and `[Year-8 Challenger]`, or up to 3 focal contenders if a close #3 matters).
  - Group the remaining networks in calm, restrained neutrals (or 2–3 muted regional tones) so the focal rivalry reads immediately without audio.
  - Never rely on color alone: pair the focal contenders with stronger label weight/contrast and direct callouts.
- **Common-fate rule:** Only dim or shift non-focal bars together when highlighting a shared analytical beat (such as the Year-8 overtake hold); avoid decorative pulsing or synchronous motion on unrelated bars.

---

## 3. 30-Second Pacing & Timeline Budget

Keep the annual progression rate **identical (`2.0 s/year`, `linear`)** before and after the Year-8 overtake so bar-growth velocity honestly reflects true annual rates of change.

| Segment | Time Window | Duration (start) | Easing | Job & On-Screen Behavior |
| --- | --- | --- | --- | --- |
| **1. Opening orienting hold** | `0.0–2.5 s` | `2.5 s` | Static hold | Frame 0 opens on the complete, labeled `[Year 1]` ranking—headline, `[unit]`, zero-based x-axis, top 8–10 bars, and `[Year 1]` badge. Zero blank frames, zero grow-from-zero entrance. |
| **2. Years 1 → 8 progression** | `2.5–16.5 s` | `14.0 s` (`2.0 s/yr` × 7 intervals) | `linear` (values & axis) | Continuous progression from `[Year 1]` to `[Year 8]`. Bars grow/shrink strictly at constant time-to-value rate; zero bounce or elastic overshoot. |
| **3. Year-8 overtake hold** | `16.5–18.0 s` | `1.5 s` | Static hold (`200 ms` settle into hold) | Freeze on the exact measured `[Year 8]` snapshot where `[Year-8 Challenger]` takes #1. Gently dim rows #3–10 (`opacity ~0.55–0.65`) and show a crisp 2–5 word direct callout anchored to #1 (e.g., `[Challenger] takes #1 — [X.X M]`). |
| **4. Years 8 → 12 progression** | `18.0–26.0 s` | `8.0 s` (`2.0 s/yr` × 4 intervals) | `linear` (values & axis) | Restore full opacity on rows #3–10 over `200 ms`, clear the Year-8 callout, and resume the exact same `2.0 s/yr` pace through `[Year 12]`. |
| **5. Closing reading hold** | `26.0–30.0 s` | `4.0 s` | Static hold | Freeze on the complete, cleanly labeled `[Year 12]` final ranking with units, interpolation footnote, and `[source]` / `[as of date]` attribution. |

- **End-of-clip rule:** Never cut to a blank logo/end card right after `[Year 12]` lands. Keep the finished `[Year 12]` chart fully readable for the entire `4.0 s` hold. Place Railspan Review branding in a quiet persistent header/footer lockup rather than replacing the chart.
- **Provisional/missing data safeguard:** If `[Year 12]` is preliminary or any network has a missing year, do not blend it seamlessly into verified actuals—mark provisional bars with a lighter/hatched fill + `Preliminary` badge and add a `0.5 s` boundary beat (trimmed from the opening/closing holds only down to `2.0 s` / `3.0 s` minimums), or break/flag missing years explicitly.

---

## 4. Axis Honesty & Rank-Swap Pacing

- **Zero baseline:** Horizontal bars remain strictly anchored at `0` for the entire clip. Never truncate the x-axis.
- **Continuous, visible x-axis rescaling:**
  - Tie the x-axis maximum smoothly to the current #1 value plus steady headroom (`~10–15%`) with **zero bounce**.
  - Slide clean, round vertical gridlines and x-axis ticks continuously across the plot as the scale expands or contracts, cross-fading entering/exiting ticks cleanly (`200–300 ms`) so viewers perceive the scale growing rather than assuming non-leading networks shrank.
- **Rank-swap choreography:**
  - **Swap duration & curve:** `300–450 ms`, `ease-in-out` on vertical `translateY` slot changes, zero overshoot.
  - **Layering:** Give the rising bar a temporary `z-index` boost and subtle contrast/outline separation so it crosses cleanly *above* the falling bar without muddying labels.
  - **No chatter / tie discipline:** Because the data is annual, interpolate monotonically between annual totals so two close cities never jitter back and forth mid-year. Use a deterministic tie-breaker (prior-year rank, then alphabetical) so tied rows never oscillate.
  - **Zero stagger:** Update all bar lengths simultaneously so every bar on screen reflects the exact same instant in time.

---

## 5. Counters, Period Labels, and Interpolation Honesty

- **Discrete period badge:** Display the active year prominently in a fixed corner (e.g., bottom-right below the lower bars or top-right) in large `tabular-nums` type using **discrete integer years only** (`[Year 1]`, `[Year 2]`, …, `[Year 12]`). Switch cleanly at each year boundary; never show invented fractional timestamps like `2019.64`.
- **Bar-end value counters:**
  - Set all counters and axis ticks in `font-variant-numeric: tabular-nums` (or monospace numerals) so digits never jitter sideways.
  - Match the dataset's real source precision (e.g., whole millions or `1` decimal place such as `[1,240.5 M]`); never cycle through invented extra decimals during interpolation.
- **Ordinal rank labels:** Update `#1`, `#2`, etc. cleanly at the exact overtake crossing/settled slot so a bar never displays `#1` while visually sitting in slot `#2`.
- **Interpolation disclosure:** Include a quiet, persistent footnote on screen: `Smoothly interpolated between annual totals.` Anchor the Year-8 overtake callout strictly to the measured `[Year 8]` value.

---

## 6. Compact Production Handoff Spec

| Stage / Element | Trigger / Window | Target & Key | Change (`from → to`) | Duration (start) | Easing | Hold | Reduced Motion (Web) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Opening state | `0.0–2.5 s` | All visible rows (`network_id`) | Static `[Year 1]` state | `—` | `—` | `2.5 s` | Show static `[Year 12]` final chart instead |
| Value & axis step | `2.5–16.5 s`, `18.0–26.0 s` | Bar widths (`network_id`) + x-axis ticks | Interpolated annual totals; `0..max` scale | `2.0 s / year` | `linear` | `0 ms` | Instant final `[Year 12]` widths & ticks |
| Rank swap | On rank crossing | Swapping rows (`network_id`) | `translateY` to new slot; rising row on top | `350 ms` | `ease-in-out` | `0 ms` | Instant final `[Year 12]` rank order |
| Boundary exit / enter | Leaving / entering Top 10 | Row (`network_id`) | Exit: slide down + `opacity 1 → 0`; Enter: slide up + `0 → 1` | Exit `200 ms` / Enter `250 ms` | `ease-in` / `ease-out` | `0 ms` | Only `[Year 12]` Top 10 rendered |
| Year-8 overtake | `16.5–18.0 s` | Rows #1–#2 + callout; rows #3–10 dim | Dim non-focal to `0.6` opacity; reveal callout | `200 ms` in/out | `ease-out` | `1.5 s` | Annotated inline on static companion |
| Closing hold | `26.0–30.0 s` | Full `[Year 12]` frame | Static final state + attribution | `—` | `—` | `4.0 s` | Same static final `[Year 12]` state |

---

## 7. Export & Pre-Ship QA Checklist

Inspect the **actual exported MP4/WebM files** (across every aspect ratio shipped to web and social) on these exact frames:

1. **Poster / Frame 0 (`0.0 s`):** Verify headline, `[unit]`, `[Year 1]` badge, zero-based axis, Top 8–10 labels, crisp contrast, zero blank canvas, and clearance from social-feed UI chrome (top/bottom safe margins).
2. **Mid-transition frame (e.g., during a rank swap + x-axis rescale):** Confirm `tabular-nums` alignment (zero horizontal digit jitter), source-precision rounding (no bogus decimals), zero label overlap, rising bar cleanly layered above falling bar, and `0` baseline intact.
3. **Boundary entry/exit frame:** Confirm the entering or departing city keeps its exact `network_id` color and label with no index-binding identity swap.
4. **Year-8 overtake hold frame (`16.5–18.0 s`):** Pause and check every displayed counter, rank order, `[Year 8]` label, and callout figure against the raw source table to the exact unit and digit.
5. **Final hold frame (`26.0–30.0 s`):** Confirm `[Year 12]` ranks, counters, units, interpolation footnote, and `[source]` / `[as of date]` attribution match the source table and stay fully visible for the full `4.0 s` without cutting early to a logo card.
6. **Silent-first mobile check:** Play once at `1×` speed muted on a phone-sized viewport; confirm the takeaway, Year-8 overtake, and final #1 are clear without audio or zooming.
7. **Codec & compression check:** Verify thin sliding gridlines, muted neutral bars, and `tabular-nums` counters remain sharp after H.264 / social-platform re-encoding.

---

## 8. Playback Controls, Reduced Motion & Accessible Fallback

- **Web embed playback controls:** Because the video runs `30 s` (`> 5 s`), never use unpausable autoplay. Provide visible, keyboard-accessible **Play / Pause**, **Scrub bar**, and **Replay** controls, plus a meaningful static **poster frame** (the complete `[Year 12]` final chart or annotated `[Year 1]` opening frame—never a blank frame).
- **Social feeds:** Because feeds autoplay muted and loop, rely on the `2.5 s` opening hold and `4.0 s` closing hold so viewers joining mid-loop or at the end can read the full frame cleanly.
- **Reduced motion (`prefers-reduced-motion: reduce`):**
  - Do not autoplay the video on the web embed.
  - Display a crisp, high-contrast **static `[Year 12]` final ranked bar chart** by default (or a static **bump/slope chart** showing `[Year 1]` → `[Year 8]` overtake → `[Year 12]` for the focal contenders and top networks), while keeping an explicit **Play video** button so users can opt into playback intentionally.
  - Zero residual morphing, pulsing, or blank frames.
- **Non-motion parity & assistive technology:**
  - Include a **1–2 sentence plain-language takeaway** directly adjacent to the embed stating the `[Year 1]` leader, the `[Year 8]` overtake, and the `[Year 12]` top-ranked network with exact figures.
  - Provide an **accessible underlying data table** (expandable inline table or downloadable CSV covering all 18 cities × 12 years) for exact lookup and print/PDF readers.
  - Add a clear `<figcaption>` / `aria-label` describing the chart and finding, mark purely decorative video chrome `aria-hidden="true"`, and do not emit per-frame `aria-live` announcements.
