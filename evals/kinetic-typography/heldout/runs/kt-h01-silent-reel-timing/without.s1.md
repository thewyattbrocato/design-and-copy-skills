### 15-Second Timeline Plan (9:16 Silent Loop)

**Structure:** 5 text beats totaling **14.25s**, separated by four **0.15s** clean-UI breaths and a **0.15s** loop-seam reset (**0.75s** total) = **15.00s exact**.  
All durations are on 0.05s increments (clean 3-frame steps at 60fps).

| Beat | Copy | Total Window | Enter | Clean Readable Hold | Exit | Post-Beat Gap |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **1. Hook** | *"Ship faster without guesswork"* | `0.00s – 2.70s` (2.70s) | `0.00s – 0.25s` (0.25s) | `0.25s – 2.45s` (**2.20s**) | `2.45s – 2.70s` (0.25s) | `2.70s – 2.85s` (0.15s) |
| **2. Feature 1** | *"Automatic test summaries"* | `2.85s – 5.45s` (2.60s) | `2.85s – 3.15s` (0.30s) | `3.15s – 5.20s` (**2.05s**) | `5.20s – 5.45s` (0.25s) | `5.45s – 5.60s` (0.15s) |
| **3. Feature 2** | *"Flags risky diffs early"* | `5.60s – 8.35s` (2.75s) | `5.60s – 5.90s` (0.30s) | `5.90s – 8.10s` (**2.20s**) | `8.10s – 8.35s` (0.25s) | `8.35s – 8.50s` (0.15s) |
| **4. Feature 3** | *"Zero extra setup"* | `8.50s – 10.75s` (2.25s) | `8.50s – 8.80s` (0.30s) | `8.80s – 10.50s` (**1.70s**) | `10.50s – 10.75s` (0.25s) | `10.75s – 10.90s` (0.15s) |
| **5. End Card** | *"Try Benchwork free today — benchwork.example"* | `10.90s – 14.85s` (3.95s) | `10.90s – 11.25s` (0.35s) | `11.25s – 14.55s` (**3.30s**) | `14.55s – 14.85s` (0.30s) | `14.85s – 15.00s` (0.15s loop reset) |

**Pacing notes:**
- **Frame 0 (`0.00s`)**: Keep the product UI/background already visible at frame 0 so the feed thumbnail and autoplay start aren't blank.
- **0.15s gaps**: Give the eye a clear beat boundary and let the product UI transition cleanly without two headlines ever overlapping.
- **Loop seam (`14.85s – 15.00s`)**: Resolve the end card back to the exact base UI state of `0.00s` so the loop restart feels seamless rather than a jump cut.

---

### Reading Speed Check (Measured on Clean Hold Only)

Moving or fading text isn't reliably readable, so rates are calculated strictly on each beat's **clean readable hold**.  
**Targets for silent mobile video with competing UI visuals:** `≤ 2.5 WPS` (`≤ 150 WPM`) and `≤ 15 CPS`, leaving ~0.7–1.0s per beat to glance at the product demo.

| Beat | Words | Chars (incl. spaces) | Clean Hold | WPS / WPM | CPS | Verdict |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **1. Hook** | 4 | 29 | 2.20s | 1.82 WPS (109 WPM) | 13.2 CPS | **Pass** — absorbs ~0.4s mobile scroll-stop latency and still leaves a comfortable read. |
| **2. Feature 1** | 3 | 24 | 2.05s | 1.46 WPS (88 WPM) | 11.7 CPS | **Pass** — ample margin for longer words (*Automatic*, *summaries*) + UI glance. |
| **3. Feature 2** | 4 | 23 | 2.20s | 1.82 WPS (109 WPM) | 10.5 CPS | **Pass** — 4 dense content words; extra 0.15s over Beat 2 covers scanning a diff highlight. |
| **4. Feature 3** | 3 | 16 | 1.70s | 1.76 WPS (106 WPM) | 9.4 CPS | **Pass** — short, punchy beat that banks time for the end card without feeling rushed. |
| **5. End Card** | 6* | 44 | 3.30s | 1.82 WPS (109 WPM) | 13.3 CPS | **Pass (with layout caveat)** — URLs carry extra cognitive load (~2 extra words of effective reading effort, ~2.4 eff. WPS); 3.30s holds up well if split onto two lines. |

*\*5 prose words + 1 URL (`benchwork.example`), excluding the em-dash.*

---

### Risks for Phone Viewing with Sound Off (9:16 Feed)

1. **Feed UI chrome covering text (safe-zone collision):** Reels, Shorts, TikTok, and LinkedIn mobile overlay captions, account info, and buttons over the bottom ~20–25%, right ~15%, and top ~12–15% of the frame. Keep all five text beats (especially the end-card URL) inside the central safe zone (`y: 15%–75%`, right margin `≥ 15%`).
2. **End-card line length and URL memorability:** `"Try Benchwork free today — benchwork.example"` is 44 characters. Set on one line on a ~390px-wide phone, it will either shrink below legibility or wrap awkwardly around the em-dash. **Fix:** stack it into two hierarchy tiers (e.g., *"Try Benchwork free today"* above a larger, high-contrast `benchwork.example`) and drop the em-dash.
3. **Attention split without audio cues:** With sound off, there is no voiceover or SFX to direct the viewer's gaze between copy and product UI. If the UI animates heavily *while* text enters, viewers miss one or the other. **Fix:** let the headline settle first (`0.25–0.30s`), then trigger the UI highlight during the clean hold.
4. **Cold-start / scroll-stop truncation on Beat 1:** Feed autoplay often stutters for 0.2–0.5s, and some platforms use frame 0 as the static cover. If `0.00s` is blank or Beat 1 fades in slowly, viewers scroll past. **Fix:** keep the UI visible at `0.00s` and consider starting Beat 1 at ~50–100% visibility on frame 0 if the platform uses frame 0 as the thumbnail.
5. **Contrast and compression legibility on small screens:** Thin weights, small UI screenshots, and light text over bright app chrome degrade quickly under mobile H.264/HEVC compression and outdoor screen glare. **Fix:** bold sans-serif at `≥ 52–64px` (on a 1080×1920 canvas) over a solid pill/scrim, with zoomed-in UI crops rather than full desktop screens.
6. **Mid-loop entry:** Viewers frequently land on a looping clip halfway through. Keep Beats 2–4 visually tied to the product context (e.g., a subtle persistent brand mark or consistent UI frame) so someone entering at `5.60s` still understands what they're seeing before it loops back to the hook.
