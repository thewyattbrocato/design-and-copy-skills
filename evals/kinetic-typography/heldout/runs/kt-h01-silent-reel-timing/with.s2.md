*Assumptions: adult audience, Latin script, 9:16 mobile feed at phone viewing distance, 100% muted, whole-block or 2-line reveals (if staggered, the stagger tail sits inside **Enter** so **Clean Hold** starts only after the final word settles).*

### 15.00 s Timing Plan & Reading-Speed Check

| Beat | On-Screen Copy | Chars / Words | Start–End | Enter | Clean Hold | Exit | Clean-Hold Speed | Check |
|---|---|---:|---|---|---|---|---|---|
| **1 (Hook)** | `Ship faster without guesswork` | 29 / 4 | `0.00–2.75 s` (`2.75 s`) | `0.00–0.20 s` (`0.20 s`) | `0.20–2.60 s` (`2.40 s`) | `2.60–2.75 s` (`0.15 s`) | **12.1 CPS** · 100 WPM | Pass (10–15 CPS display band) |
| *Gap* | *Visual breath* | — | `2.75–2.85 s` (`0.10 s`) | — | — | — | — | Prevents same-spot flicker |
| **2 (Feature 1)** | `Automatic test summaries` | 24 / 3 | `2.85–5.30 s` (`2.45 s`) | `2.85–3.05 s` (`0.20 s`) | `3.05–5.15 s` (`2.10 s`) | `5.15–5.30 s` (`0.15 s`) | **11.4 CPS** · 86 WPM | Pass (room for technical phrase) |
| *Gap* | *Visual breath* | — | `5.30–5.40 s` (`0.10 s`) | — | — | — | — | — |
| **3 (Feature 2)** | `Flags risky diffs early` | 23 / 4 | `5.40–7.85 s` (`2.45 s`) | `5.40–5.60 s` (`0.20 s`) | `5.60–7.70 s` (`2.10 s`) | `7.70–7.85 s` (`0.15 s`) | **11.0 CPS** · 114 WPM | Pass (extra margin for "diffs") |
| *Gap* | *Visual breath* | — | `7.85–7.95 s` (`0.10 s`) | — | — | — | — | — |
| **4 (Feature 3)** | `Zero extra setup` | 16 / 3 | `7.95–9.95 s` (`2.00 s`) | `7.95–8.15 s` (`0.20 s`) | `8.15–9.80 s` (`1.65 s`) | `9.80–9.95 s` (`0.15 s`) | **9.7 CPS** · 109 WPM | Pass (well above `0.83 s` floor) |
| *Gap* | *Visual breath* | — | `9.95–10.05 s` (`0.10 s`) | — | — | — | — | — |
| **5 (End Card)** | `Try Benchwork free today — benchwork.example` | 44 / 5* | `10.05–15.00 s` (`4.95 s`) | `10.05–10.30 s` (`0.25 s`) | `10.30–14.80 s` (`4.50 s`) | `14.80–15.00 s` (`0.20 s`) | **9.8 CPS** · 67 WPM | Pass (8–12 CPS URL/brand band) |

*\*Beat 5 counts `benchwork.example` as 1 token (4 words + 1 URL); character count includes spaces and the em dash.*

**Reading-speed summary:**
- **Formula:** `CPS = chars_with_spaces / clean_hold_s`, `WPM = (words / clean_hold_s) × 60`. Enter and exit are excluded from reading time.
- **Pacing balance:** Beats 1–4 sit at **9.7–12.1 CPS**, staying comfortably below the 15 CPS display ceiling to absorb muted viewing and moving product footage behind the copy. Beat 5 gets **4.50 s** of clean hold (**9.8 CPS**) so viewers can read and remember an unfamiliar brand and URL before the loop resets.
- **Minimum floor & flash safety:** Every hold is well above the `0.83 s` minimum readable floor, and cue transitions stay well under 3 flashes/sec.

---

### Risks for 9:16 Phone Viewing with Sound Off

1. **Platform chrome covering text:** On 9:16 feeds (Reels, Shorts, TikTok), the top **~14–19%**, right **~16–20%** (action rail), and bottom **~24–32%** (handle, caption, audio bar, nav) are routinely obscured. Keep all five beats inside the central safe box and verify against a mock UI overlay before export.
2. **Beat 5 line length and wrapping (44 chars):** In 9:16, display lines should stay around **18–28 chars/line** so type stays large enough at phone distance. Do not put Beat 5 on one shrinking line; stack it cleanly on two lines and drop the em dash:
   - Line 1: `Try Benchwork free today` (24 chars)
   - Line 2: `benchwork.example` (17 chars, distinct weight/plate so the URL never wraps mid-domain)
3. **Blank `t=0` thumbnail / autoplay stall:** If Beat 1 animates from `opacity: 0` at `0.00 s`, the feed poster frame or a paused autoplay shows an empty frame. Either start Beat 1 already visible at `0.00 s` or set the exported poster frame to a settled Beat 1 frame (e.g., `0.40 s`).
4. **Scroll-in attention loss on Beat 1:** Viewers scrolling a feed often lose the first `0.30–0.50 s` while the clip enters the viewport. Beat 1's `2.40 s` hold gives buffer, but avoid slow staggered word reveals—use a single whole-block or 2-line entrance so the hook is readable immediately.
5. **Contrast dips over bright product UI:** Light-mode app screens or fast scrolling demos wash out bare white text on phones outdoors. Place Beats 1–4 over a consistent semi-opaque backing plate (75–90% opacity) or directional scrim achieving **>= 3:1** for large display type (**>= 4.5:1** for smaller URLs/subtext) against the brightest footage frame, using `500–700` font weights so compression doesn't chew up thin strokes. Put Beat 5 on a **clean solid backdrop card** with zero competing UI motion.
6. **Descender clipping in reveal masks:** Letters like `p`, `g`, `y` (in `Ship`, `Flags`, `risky`, `early`, `Try`, `today`, `example`) get sliced if masked with tight `line-height: 1.0`. Use `line-height >= 1.2` and add vertical padding inside any wipe/clip mask.
7. **Silent-only clarity & visual pairing:** With no voiceover to explain `"Flags risky diffs early"` or `"Automatic test summaries"`, pair each beat with one clear, zoomed-in UI visual (no competing sidebars or secondary callouts) so the product footage proves the claim without audio.
8. **Reduced motion (if web-embedded):** Under `prefers-reduced-motion: reduce`, replace slides/wipes with static cuts or brief calm fades while keeping the exact clean-hold durations intact.
