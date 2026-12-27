*Assumptions: adult audience, Latin script, 16×9 landscape desktop/laptop product walkthrough (with 9×16 adaptation notes below), sound may be off, narrated voiceover present, `prefers-reduced-motion` and accessibility respected.*

---

## 1. Evaluation of the Producer's Direction

The proposed direction will actively hurt comprehension and product clarity. Ranked by severity:

1. **Verbatim duplication creates split attention (Critical)**
   - *Problem:* Mirroring every spoken word in giant bouncing center text while also running bottom subtitles forces viewers to read the same script in two conflicting styles at once while trying to listen and watch a product demo. This causes visual fatigue and worse recall, not higher retention.
   - *Fix:* Separate the two jobs. Use calm bottom captions for the full spoken script, and limit center/display typography to sparse 2–6 word structural beats or key numbers at topic transitions.

2. **Huge center-screen text obstructs the product (Critical)**
   - *Problem:* In a product walkthrough, the UI is the proof. Covering the center of the frame for 45 seconds turns a walkthrough into a lyric video where viewers cannot see the clicks, states, or outcomes being narrated.
   - *Fix:* Keep display titles out of the active UI focal area—use brief solid/scrim title cards at the open and close, and place mid-video callouts in quiet negative space or a side band, leaving most of the runtime free of display text.

3. **Word-by-word pop + bounce + color highlights breaks reading speed and risks flash fatigue (High)**
   - *Problem:* Natural narration runs ~150–180 WPM (~2.5–3 words/sec). Popping every word individually with bounce leaves almost zero **clean readable hold** (most words flash under the ~0.83 s readability floor), and rapid pop/color shifts can approach or exceed 3 flashes/sec. Stacking bounce + scale + color highlights adds noise without aiding comprehension.
   - *Fix:* Use the coarsest split unit that earns the beat (whole block or line-by-line with 60–120 ms stagger), animate 1–2 properties only (`transform` + `opacity` or a padded `clip-path` wipe), and budget every cue from **clean hold** alone.

4. **Burned-in subtitles remove viewer control (Medium)**
   - *Problem:* Hard-burning subtitles across the bottom locks them on for viewers who don't need them, prevents screen-reader/styling overrides, and risks colliding with player scrub bars (~bottom 8–10% in 16×9) or social feed chrome (~bottom 24–32% in 9×16).
   - *Fix:* Deliver captions as a separate toggleable WebVTT/SRT track wherever the player supports it. Only burn captions in for platforms that lack native CC support, and always place them inside the format's bottom safe lane on a consistent high-contrast plate.

5. **Unchecked contrast over bright/moving UI frames (Medium)**
   - *Problem:* Product UIs are frequently light-mode or high-contrast; bare bold text with color highlights will fail contrast whenever the screen scrolls or switches views.
   - *Fix:* Anchor every over-footage text block on a semi-opaque backing plate (75–90% opacity) or directional scrim, verified against the brightest UI frame (≥ 4.5:1 for captions, ≥ 3:1 for large display type).

---

## 2. Revised On-Screen Text Plan (45-Second Walkthrough)

### Two-Layer Text Architecture

| Layer | Role | Placement & Sizing (16×9) | Motion & Style | Pacing & Limits |
|---|---|---|---|---|
| **1. Captions (Speech Track)** | Carry complete spoken narration faithfully for muted, deaf, or HoH viewers | Bottom safe lane (above bottom 10% scrub bar), 5–10% horizontal margins; 75–90% dark backing plate, ≥ 4.5:1 contrast, weight 500–600 | Crisp cue swaps only—**no bounce, no word pop, no position jumps**; toggleable WebVTT/SRT where supported | Max 2 lines, ~37–42 chars/line, balanced phrase breaks; target **≤ 15–17 CPS** on clean hold (lower than the 17–20 CPS ceiling because UI motion competes behind it); hold floor ≥ 0.83 s, ceiling ≤ 7.0 s |
| **2. Display Titles & Callouts** | Hook, chapter signposts, and 1–2 proof numbers—never verbatim VO | Solid/scrim card for open & close; quiet top-left/side negative space for mid-demo callouts (never center-blocking active UI); ≥ 3:1 contrast | Whole block or line-by-line (60–120 ms stagger); 8–24 px slide + opacity or padded mask (`line-height ≥ 1.2` with descender clearance); ease-out enter `0.25–0.30 s`, exit `0.20–0.25 s` | 2–6 words max per beat; target **≤ 10–12 CPS** on clean hold (extra 20–40% buffer over moving UI and unfamiliar URLs/numbers); **one focal text zone at a time** |

---

### Sample 45-Second Display-Text Timing Budget

All CPS/WPM values are computed on **clean hold only** (`enter` and `exit` excluded), leaving ~26 seconds of unobstructed product UI between beats (captions continue calmly in the bottom lane throughout).

| Window | Beat / Zone | Sample Copy | Chars / Words | Enter / Clean Hold / Exit | Clean-Hold Speed | Notes |
|---|---|---|---:|---:|---:|---|
| `0:00.00–0:03.50` | Opening title card (clean backdrop) | `Ship releases in half the time` | 30 / 6 | `0.30 s` / `2.95 s` / `0.25 s` | `10.2 CPS` / `122 WPM` | Doubles as clean `t=0` / poster frame (renders visible, not `opacity: 0`) |
| `0:03.50–0:11.00` | *Open UI demo* | *(No display title)* | — | — | — | Captions only; viewer tracks live UI setup |
| `0:11.00–0:14.20` | Chapter callout 1 (quiet side/top plate) | `1. Auto-sync your repo` | 22 / 4 | `0.25 s` / `2.75 s` / `0.20 s` | `8.0 CPS` / `87 WPM` | Extra hold buffer for competing UI motion |
| `0:14.20–0:24.00` | *Open UI demo* | *(No display title)* | — | — | — | Captions only |
| `0:24.00–0:27.30` | Proof callout 2 (side plate, `tabular-nums`) | `42% fewer build errors` | 22 / 4 | `0.25 s` / `2.85 s` / `0.20 s` | `7.7 CPS` / `84 WPM` | Number + UI motion buffer |
| `0:27.30–0:36.00` | *Open UI demo* | *(No display title)* | — | — | — | Captions only |
| `0:36.00–0:39.00` | Chapter callout 3 (quiet side/top plate) | `One-click rollback` | 18 / 2 | `0.25 s` / `2.55 s` / `0.20 s` | `7.1 CPS` / `47 WPM` | Short, scannable transition beat |
| `0:39.00–0:39.20` | *Visual breath* | *(Clear)* | — | `0.20 s` gap | — | Signals scene change before end card |
| `0:39.20–0:45.00` | Closing CTA end card (solid backdrop) | `Try free at acme.example` | 24 / 4 | `0.30 s` / `5.50 s` / `0.00 s` | `4.4 CPS` / `44 WPM` | Extra recall hold for unfamiliar URL; holds clean on final frame |

---

### Format, Accessibility & QA Guardrails

- **If cross-posted to 9×16 vertical:** Re-layout rather than scaling down. Keep captions and callouts clear of the top 14–19% header, right 16–20% action rail, and bottom 24–32% handle/caption chrome; shorten caption lines to ~24–32 chars and display titles to ~18–28 chars.
- **Reduced motion & web embeds:** If rendered in HTML/CSS/SVG rather than baked video, honor `prefers-reduced-motion: reduce` by removing slides/masks (instant appear or brief calm fade) while keeping the exact same clean-hold durations, and preserve intact phrases for screen readers (`aria-label` on wrapper, visual fragments `aria-hidden="true"`).
- **Pre-export sign-off checks:**
  1. Watch once **muted**—confirm the 5 display beats + UI demo communicate the full story even if captions are toggled off.
  2. Read each display beat aloud calmly *after* its entrance settles—confirm you finish with breathing room before exit starts.
  3. Scrub to the brightest UI frame behind every callout and caption—confirm contrast holds and zero descenders (`g`, `y`, `p`, `j`) are clipped by masks.
  4. Provide a clean poster frame and a full text transcript alongside the video.
