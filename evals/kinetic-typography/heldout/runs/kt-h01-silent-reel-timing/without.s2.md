### Master Timing Plan (15.00s Loop, 30 fps Reference)

Total duration: **15.00s** (450 frames) — **12.80s** (85.3%) clean readable hold, **2.20s** (14.7%) transitions.

| Beat | On-Screen Copy | Total Window | Enter | Clean Readable Hold | Exit |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1. Hook** | *"Ship faster without guesswork"* | `0.00s – 2.70s` (2.70s) | `0.00s – 0.20s` (0.20s / 6f) | `0.20s – 2.50s` (**2.30s** / 69f) | `2.50s – 2.70s` (0.20s / 6f) |
| **2. Feature 1** | *"Automatic test summaries"* | `2.70s – 5.50s` (2.80s) | `2.70s – 2.90s` (0.20s / 6f) | `2.90s – 5.30s` (**2.40s** / 72f) | `5.30s – 5.50s` (0.20s / 6f) |
| **3. Feature 2** | *"Flags risky diffs early"* | `5.50s – 8.40s` (2.90s) | `5.50s – 5.70s` (0.20s / 6f) | `5.70s – 8.20s` (**2.50s** / 75f) | `8.20s – 8.40s` (0.20s / 6f) |
| **4. Feature 3** | *"Zero extra setup"* | `8.40s – 10.80s` (2.40s) | `8.40s – 8.60s` (0.20s / 6f) | `8.60s – 10.60s` (**2.00s** / 60f) | `10.60s – 10.80s` (0.20s / 6f) |
| **5. End Card** | *"Try Benchwork free today — benchwork.example"* | `10.80s – 15.00s` (4.20s) | `10.80s – 11.10s` (0.30s / 9f) | `11.10s – 14.70s` (**3.60s** / 108f) | `14.70s – 15.00s` (0.30s / 9f) |

**Pacing notes:**
- **Beat 1** uses a fast `0.20s` enter and a `2.30s` hold to absorb ~0.50s of feed scroll-stop latency while keeping the hook punchy. Start frame `0.00s` already partially visible (e.g., 60–70% opacity or subtle slide-settle) so the thumbnail and loop seam never flash blank.
- **Beats 2–4** keep a uniform `0.20s` enter/exit cadence to create a silent visual rhythm; Beat 3 gets an extra `0.10s` hold because *"risky diffs"* takes slightly more cognitive parsing alongside a UI highlight.
- **Beat 5** slows transitions to `0.30s` and holds for `3.60s` so viewers can read the CTA, parse the domain, and register the brand before the loop resets at `15.00s`.

---

### Reading Speed Check (Measured on Clean Hold Only)

Target benchmark for silent mobile video with competing product visuals underneath: **≤ 15–17 chars/sec (CPS)** and **≤ 2.5–3.0 words/sec (150–180 WPM)**, with a **≥ 2.0s** floor so the eye can bounce between copy and UI.

| Beat | Words | Chars (incl. spaces) | Clean Hold | Words / sec (WPM) | Chars / sec (CPS) | Status |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **1. Hook** | 4 | 29 | 2.30s | 1.74 (104 WPM)* | 12.6 CPS* | Pass (room for scroll-stop) |
| **2. Feature 1** | 3 | 24 | 2.40s | 1.25 (75 WPM) | 10.0 CPS | Pass (ample UI-glance time) |
| **3. Feature 2** | 4 | 23 | 2.50s | 1.60 (96 WPM) | 9.2 CPS | Pass (ample UI-glance time) |
| **4. Feature 3** | 3 | 16 | 2.00s | 1.50 (90 WPM) | 8.0 CPS | Pass (brisk, hits 2.0s floor) |
| **5. End Card** | 6–7** | 44 | 3.60s | 1.67–1.94 (100–117 WPM) | 12.2 CPS | Pass (time to retain URL) |

*\*Even subtracting 0.50s for scroll-stop latency (1.80s effective hold), Beat 1 stays at 2.22 words/sec (133 WPM) and 16.1 CPS.*  
*\*\*5 prose words + domain (`benchwork.example` reads as ~2 spoken words: "benchwork dot example").*

---

### Risks for Silent 9:16 Phone Viewing (and Mitigations)

1. **Platform UI occlusion (safe-zone collision):** Reels, TikTok, and Shorts cover the bottom ~20–25% (captions/CTA), right ~15% (action buttons), and top ~10–15% (status bar/tabs).
   - *Mitigation:* Lock all five text beats inside the center-left safe band (roughly 15%–70% from top, generous right margin) so Beat 5's URL is never hidden behind the caption or like rail.
2. **Beat 5 line-wrap and non-clickable URL friction:** At 44 characters, `"Try Benchwork free today — benchwork.example"` will shrink too small or wrap awkwardly on a narrow 9:16 screen. Viewers also cannot tap an on-screen URL in a video.
   - *Mitigation:* Drop the em-dash and stack into two visual tiers—**Try Benchwork free today** on top, and `benchwork.example` below in a distinct high-contrast pill or monospace style so it is easy to scan and remember.
3. **Sequential eye-split without voiceover:** With sound off, viewers cannot listen to the copy while watching the product UI—they have to read the text, look at the UI, and look back.
   - *Mitigation:* Anchor Beats 1–4 in the exact same screen coordinates so the eye never hunts for the next title, and time any UI animation (e.g., highlighting a risky diff) to settle during the middle of the clean hold rather than during text transitions.
4. **Blank first frame / jarring loop reset:** Without an audio swell or hit to signal the end, a hard fade to black at `15.00s` looks like a dead frame or broken loop.
   - *Mitigation:* Keep a continuous background/surface across `14.70s → 0.20s`, make the end card visually distinct (e.g., cleaner backdrop), and ensure frame `0.00s` already shows Beat 1 settling into place.
5. **Feed compression & glare legibility:** Cellular video compression smears thin strokes and low-contrast overlays, especially outdoors on a phone.
   - *Mitigation:* Use semibold/bold sans-serif type (≥ 48–64 px on a 1080×1920 canvas), high contrast (≥ 7:1 where possible), and a subtle dark/light scrim behind text whenever it sits over product UI.
