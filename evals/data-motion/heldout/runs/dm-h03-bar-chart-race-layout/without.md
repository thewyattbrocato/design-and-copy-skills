# Railspan Review — 30-Second Silent-First Bar-Chart Race Specification

**Deliverable:** 30.00-second silent-first animated bar-chart race (`1,800 frames @ 60 fps`)  
**Dataset:** 18 municipal rail networks, 12 annual ridership periods (`Year 1`–`Year 12`), major `#1` overtake in `Year 8`  
**Channels:** Web article embed + social feeds (muted autoplay)

---

## 1. Visible Row Count & Viewport Layout

Show the **Top 10 networks** out of the 18-city dataset.

- **Why 10 rows:**
  - All 18 rows shrink bar height and typography below mobile feed legibility (`375px` viewport width) and create low-stakes visual chatter at the bottom that distracts from the `#1` overtake.
  - Fewer than 8 rows hides too much of the 18-city pool and makes new entrants feel abrupt.
  - **10 rows** balances readable bar thickness, clear mobile typography, and meaningful mid-table movement.
- **Dataset honesty header:** State the scope explicitly in the persistent subtitle—e.g., *Top 10 of 18 tracked municipal rail networks · Annual unlinked passenger trips (millions)*—so viewers know 8 cities sit below the cutoff.
- **Entry/exit staging (Row 11 slot):** Reserve a clipped staging slot directly below Row 10. Cities entering the Top 10 glide upward from Row 11 while fading `0% → 100%` opacity over `350 ms`; exiting cities glide downward into Row 11 and fade `100% → 0%`. Never pop bars in or out instantaneously.
- **Typography floors (at 1080p master):**
  - Chart title: `38–44 px` bold
  - Subtitle / units: `22–24 px` regular
  - Bar city labels & value counters: `26–30 px` semibold
  - Axis ticks & source line: `18–20 px` regular (minimum legible size when scaled to a `375 px` phone screen)

---

## 2. Identity Constancy Across 12 Years

Every one of the **18 cities** gets a permanent visual identity before animation begins. Identity never changes if a city drops out of the Top 10 and re-enters later.

- **Color encoding (no 18-color rainbow):**
  - Use a **4–5 hue colorblind-safe regional palette** (e.g., East Asia, Europe, Americas, South/Southeast Asia, Eurasia) derived from muted editorial tones (Okabe-Ito–safe, tested in deuteranopia/protanopia/grayscale), with a compact horizontal legend in the header.
  - **Narrative emphasis without re-coloring:** Keep the defending Year-1 `#1` and the Year-8 challenger in their true regional hues, and differentiate them only via subtle luminance/saturation lift or a crisp `2 px` keyline during the Year-8 overtake. Never change a city's base color mid-clip, and never recycle a color from an exiting city.
- **Fixed rank gutter vs. moving bars:**
  - Pin rank numerals (`1`–`10`) in a static left gutter. Bars and city labels move vertically beside the fixed rank column so the viewer always knows which slot is `#1`.
- **Canonical labels:**
  - Lock one concise, unchanging city/network name per row (e.g., `Tokyo`, `Shanghai`, `Beijing`, `Moscow`, `Seoul`, `New York`) plus an optional 2-letter ISO country code pill (`JP`, `CN`, `RU`, `KR`, `US`). Avoid miniature country flags—they blur into noise at mobile social bitrates.
  - Place city labels **left-aligned inside the bar** only if the shortest visible bar always exceeds label width; otherwise, **right-align city labels in a dedicated left label column** (recommended for 10-row transit data where `#1` can be `4×–6×` larger than `#10`, preventing awkward inside-to-outside label jumping).

---

## 3. Master Pacing Budget (30.00s / 1,800 Frames @ 60 fps)

Twelve annual data points contain **11 inter-year transitions** (`Y1→Y2` through `Y11→Y12`).

| Timecode | Duration | Frames | Segment | Purpose |
| :--- | :--- | :--- | :--- | :--- |
| `00.00s – 01.50s` | `1.50 s` | `0 – 90` | **Year 1 Opening Hold** | Start immediately on live Year 1 data (no blank intro card). Anchor viewer on initial `#1` and units. |
| `01.50s – 13.50s` | `12.00 s` | `90 – 810` | **Years 1 → 7** (`6 × 2.00 s`) | Steady baseline cadence; viewer builds rhythmic expectation of time passing. |
| `13.50s – 16.00s` | `2.50 s` | `810 – 960` | **Year 7 → 8 Overtake Ramp** | Slight 25% slowdown as challenger closes gap and crosses into `#1`. |
| `16.00s – 18.00s` | `2.00 s` | `960 – 1080` | **Year 8 Overtake Beat** | Clock pauses cleanly on Year 8; silent callout highlights the new `#1` and margin. |
| `18.00s – 26.00s` | `8.00 s` | `1080 – 1560` | **Years 8 → 12** (`4 × 2.00 s`) | Resume baseline cadence to show whether the new `#1` holds or widens its lead. |
| `26.00s – 30.00s` | `4.00 s` | `1560 – 1800` | **Year 12 Final Hold** | Full settle; viewer reads final standings, gap, and source before loop or stop. |

---

## 4. Rank-Swap Pacing & Motion Honesty

Decouple **data value interpolation (X-axis)** from **rank position transitions (Y-axis)**:

- **X-axis bar lengths (linear interpolation):**
  - Interpolate annual ridership **linearly** between `Year t` and `Year t+1`. Do not apply elastic, overshoot, or steep cubic easing to bar lengths—those invent fake mid-year surges or stalls that do not exist in annual data.
- **Zero baseline & dynamic x-axis scale:**
  - The x-axis **must always start at `0`**.
  - Scale the x-axis maximum continuously to `1.08 × current #1 value` (smoothly tracked frame-by-frame) with moving vertical gridlines and labeled ticks (`0`, `1,000M`, `2,000M`, `3,000M`) so viewers can immediately tell whether `#1` is growing or `#2` is shrinking.
- **Y-axis rank swaps (eased vertical glide):**
  - Trigger a Y-slot swap the frame City B's interpolated value exceeds City A's.
  - Duration: **`400 ms` (`24 frames`)** with smooth ease-out (`cubic-bezier(0.22, 1, 0.36, 1)`).
  - **Z-order during crossing:** The climbing bar renders above the descending bar with a `2 px` background-colored outer stroke (or subtle drop shadow) so overlapping bars never visually merge.
- **Tie & anti-jitter rule:**
  - Linear annual interpolation prevents mid-year oscillation between any pair of cities. If two cities finish a year within `< 0.5%` (or exact tie), preserve prior-year rank order until a strict lead appears.
  - If 3+ mid-table cities cross on the exact same frame, stagger only their Y-swap start by `50 ms` (`3 frames`) to keep the vertical motion legible while leaving X-values exact.

---

## 5. Handling the Year-8 Overtake & End of Clip

### Year-8 Overtake (`13.50s – 18.00s`)
- **Crossing highlight (`13.50s – 16.00s`):** As the challenger crosses `#1`, keep it on top z-order with a crisp `2 px` high-contrast border.
- **Silent-first callout (`16.00s – 18.00s`):**
  - Freeze all bar lengths and counters cleanly at `Year 8` exact values.
  - Dim Rows `3–10` to `72%` opacity over `250 ms`, keeping Rows `1–2` at `100%`.
  - Display a compact annotation card anchored in open space (never overlapping bar ends or value counters):
    - Line 1 (bold): **`Year 8: [Challenger] takes #1`**
    - Line 2 (tabular): **`[Value] (+[Margin] over [Prior #1])`**
  - At `17.60s`, fade the callout out and restore Rows `3–10` to `100%` opacity over `400 ms` before resuming `Year 8 → 9`.
- **Time-honesty indicator:** The bottom timeline progress bar must visibly slow during `13.50s–16.00s` and pause on a highlighted **Year 8 marker dot** during `16.00s–18.00s`, making it obvious that playback paused for an editorial beat rather than ridership stalling.

### End of Clip (`26.00s – 30.00s`)
- All bars and Y-swaps must fully settle by `26.20s` (no residual drift).
- Display a clean end-state footer badge: `Final standings (Year 12)` and full attribution (`Source: [Dataset] · Annual unlinked municipal rail boardings`).
- **No fade to black:** Hold the final settled frame cleanly through frame `1800` so social-feed auto-looping feels intentional and paused viewers can read the final chart without hitting a black screen.

---

## 6. Counters, Units & Period Labels

- **Tabular numerals everywhere:** Enforce `font-variant-numeric: tabular-nums lining-nums` on bar value labels, x-axis ticks, callout numbers, and the year readout so digits never jitter horizontally.
- **Single consistent unit:** Pick **one unit** across the entire chart and all 12 years—e.g., **millions (`3,420M`, `870M`)** or **billions to 2 decimals (`3.42B`, `0.87B`)**. Never mix `B` and `M` in the same column.
- **Value label placement:** Pin each bar's numeric counter `10–12 px` outside the right bar tip, moving with the bar. Reserve a fixed right margin wide enough for the widest Year-12 value so labels never clip at the right edge.
- **Period readout & timeline:**
  - Place the primary **Year readout** (`YYYY` or `Year 1`–`Year 12`) in the **top-right header** (`56–68 px` bold, `tabular-nums`)—never in the bottom-right plot area where long lower-ranked bars can collide with it.
  - Pair it with a **12-tick linear timeline bar** along the bottom edge (`Year 1` through `Year 12`), with a subtle playhead fill and a distinct diamond/dot on `Year 8`.
  - **No fake sub-annual labels:** Because the source data is annual, show integer years only—do not fabricate month or quarter labels (`Jan`, `Q2`) during interpolation. Include a brief subtle note (`Interpolated between annual totals`) in the footer.

---

## 7. Export & QA Specification

### Master & Channel Deliverables
| Deliverable | Aspect / Resolution | Safe Zones | Target Use |
| :--- | :--- | :--- | :--- |
| **Web Master** | `16:9` (`1920×1080`) | `48 px` outer padding | Article embed, desktop share |
| **Social Feed** | `4:5` (`1080×1350`) | `56 px` outer padding | LinkedIn, Instagram, X feeds |
| **Vertical (optional)** | `9:16` (`1080×1920`) | Top `14%`, bottom `20%`, right `12%` clear of UI chrome | Reels, Shorts, TikTok |

### Encoding Parameters
- **Frame rate:** `60 fps` Constant Frame Rate (CFR).
- **Primary codec:** H.264 (`avc1`), High Profile, Level `4.2`, `yuv420p`, progressive, BT.709 color tags (`-colorspace bt709 -color_trc bt709 -color_primaries bt709`), `-movflags +faststart`.
- **Web optimization:** Optional WebM (`VP9` or `AV1`) secondary source for `<video>` with H.264 fallback; target `≤ 10 MB` for web embed (`8–12 Mbps` 2-pass VBR for master).
- **Audio:** Strip audio track completely (`-an`) so muted autoplay works reliably with zero audio-codec overhead.
- **Poster frame:** Export a crisp PNG/WebP poster (`Year 1` settled state or `Year 8` overtake frame with headline) for `<video poster="...">` so embeds never flash black before load.

### Pre-Publish QA Checklist
1. **Data accuracy spot-check:** Scrub to `00.00s` (Year 1), every integer year tick, the exact Year 7→8 crossing frame, `16.00s` (Year 8 hold), and `26.20s` (Year 12). Verify every visible counter matches the source CSV exactly and every bar's pixel width matches `value / axis_max` within `±1 px`.
2. **Zero-baseline & axis check:** Confirm `0` stays pinned at the left axis on every frame and no bar or value label clips off the right edge.
3. **Silent comprehension check:** Watch once at `1×` speed on a phone (`375 px` width) with sound off. Confirm a first-time viewer can state (a) what is measured, (b) who led in Year 1, (c) who overtook `#1` in Year 8, and (d) who finished `#1` in Year 12.
4. **Compression & color check:** Inspect `yuv420p` export for macroblocking around thin vertical gridlines, tabular digits, and high-saturation bar edges. Verify WCAG AA contrast (`≥ 4.5:1` for all text; `≥ 3:1` for bars vs. canvas) and colorblind distinguishability.
5. **Loop & playback check:** Confirm clean loop boundary (`30.00s → 00.00s`) and verify web embed loads with visible Play/Pause, Restart, and timeline scrubbing controls.

---

## 8. Reduced-Motion & Accessible Fallback

- **Respect `prefers-reduced-motion: reduce`:**
  - Never autoplay the animated video when `prefers-reduced-motion: reduce` is enabled.
  - Render a **static high-resolution summary graphic** by default (a 3-panel snapshot or slopegraph comparing **Year 1**, **Year 8 overtake**, and **Year 12 final standings** for the Top 10, with the Year-8 overtake clearly annotated) OR a **stepped year switcher** (`Year 1`–`Year 12` discrete buttons with instant, non-animated updates).
  - Provide an explicit *"Play animated version"* button if a reduced-motion user chooses to opt in.
- **Player controls (all web users):**
  - Include keyboard-accessible Play/Pause (`Space`), scrub bar (`Left/Right` arrows), and Restart controls. Do not force an unpausable infinite loop.
- **Screen-reader & data parity:**
  - Attach `aria-label` and `aria-describedby` to the `<figure>`/`<video>` pointing to a **concise text summary** directly beneath or adjacent to the embed stating: dataset scope (18 cities, 12 years), Year 1 `#1`, the Year 8 overtake (cities and margin), Year 12 Top 3, and ridership definition/source.
  - Provide a collapsible **semantic HTML `<table>`** containing all **18 cities × 12 years** (with proper `<th scope="col|row">` headers) plus a downloadable **CSV** link.
- **Social feed accessibility:**
  - Include the key milestones (Year 1 leader, Year 8 overtake, Year 12 Top 3, and data source) in the post caption or platform alt-text field, linking back to the *Railspan Review* article with the full 18-city table.
