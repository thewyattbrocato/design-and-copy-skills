*Assumptions: adult audience, Latin script, sound off, phone-distance 9:16 feed viewing, frame-based looping playback (15.00 s total), and `prefers-reduced-motion` honored if web-rendered.*

### 15-second timing plan (0.00–15.00 s)

Each cue is budgeted as **enter + clean readable hold + exit**, with a `0.10 s` visual breath between Beats 1–5 so consecutive text swaps read as distinct statements rather than a flicker. Reading speed is computed on **clean hold only**.

| Beat | Copy | Chars / Words | Cue Window | Enter | Clean Hold | Exit | Gap After | Hold CPS | Hold WPM | Status |
|---|---|---:|---|---|---|---|---|---:|---:|---|
| **1 (Hook)** | `Ship faster without guesswork` | 29 / 4 | `0.00–2.70 s` (`2.70 s`) | `0.00–0.20 s` (`0.20 s`) | `0.20–2.55 s` (`2.35 s`) | `2.55–2.70 s` (`0.15 s`) | `0.10 s` (`2.70–2.80 s`) | **12.3** | **102** | Pass (display target: 10–15 CPS) |
| **2 (Feature 1)** | `Automatic test summaries` | 24 / 3 | `2.80–5.25 s` (`2.45 s`) | `2.80–3.00 s` (`0.20 s`) | `3.00–5.10 s` (`2.10 s`) | `5.10–5.25 s` (`0.15 s`) | `0.10 s` (`5.25–5.35 s`) | **11.4** | **86** | Pass (display target: 10–15 CPS) |
| **3 (Feature 2)** | `Flags risky diffs early` | 23 / 4 | `5.35–7.80 s` (`2.45 s`) | `5.35–5.55 s` (`0.20 s`) | `5.55–7.65 s` (`2.10 s`) | `7.65–7.80 s` (`0.15 s`) | `0.10 s` (`7.80–7.90 s`) | **11.0** | **114** | Pass (display target: 10–15 CPS) |
| **4 (Feature 3)** | `Zero extra setup` | 16 / 3 | `7.90–9.90 s` (`2.00 s`) | `7.90–8.10 s` (`0.20 s`) | `8.10–9.75 s` (`1.65 s`) | `9.75–9.90 s` (`0.15 s`) | `0.10 s` (`9.90–10.00 s`) | **9.7** | **109** | Pass (well above 0.83 s floor) |
| **5 (End card)** | `Try Benchwork free today — benchwork.example` | 44 / 5* | `10.00–15.00 s` (`5.00 s`) | `10.00–10.25 s` (`0.25 s`) | `10.25–14.85 s` (`4.60 s`) | `14.85–15.00 s` (`0.15 s`) | Loop seam | **9.6** | **65** | Pass (URL/brand target: 8–12 CPS + buffer) |

*\*Word count for Beat 5 counts `benchwork.example` as 1 word and excludes the em-dash (`—`); character count includes all spaces and punctuation (44 chars).*

**Budget math check:**
- Transitions: `4 × (0.20 + 0.15) + (0.25 + 0.15) = 1.80 s`
- Inter-beat breaths: `4 × 0.10 = 0.40 s`
- Total clean holds: `2.35 + 2.10 + 2.10 + 1.65 + 4.60 = 12.80 s`
- **Total runtime:** `1.80 + 0.40 + 12.80 = 15.00 s`

### Reading-speed checks

- **Beats 1–4 (9.7–12.3 CPS / 86–114 WPM):** All sit comfortably inside the 10–15 CPS / 100–140 WPM band for display titles over motion, leaving headroom for sound-off phone glances. Every hold is well above the `0.83 s` minimum readable floor.
- **Beat 5 (9.6 CPS / 65 WPM):** Unfamiliar brand names and domains cannot be predicted from context. At 12 CPS, 44 characters require `3.67 s`; the `4.60 s` clean hold adds `+0.93 s` of recall buffer so viewers can read and remember `benchwork.example` without pausing.
- **Animation unit:** Use **whole-block** or **line-by-line** reveals (not word-by-word or character-by-character). If you stagger a two-line beat by `80 ms`, deduct that stagger from the clean hold or fold it inside the `0.20 s` enter window so the final word is still settled by the hold start timestamp.

### Risks for 9:16 phone viewing with sound off

1. **Platform UI chrome occlusion:** On Reels, Shorts, and TikTok, the top **~14–19%** (header/search), right **~16–20%** (like/comment/share rail), and bottom **~24–32%** (handle, caption block, audio ticker, nav bar) are covered. Keep all five beats inside the central safe zone (`~6–10%` left, `~16–20%` right, `~14–19%` top, `~24–32%` bottom) and export a guide-overlay check frame before shipping.
2. **End-card wrapping and URL legibility:** At 44 characters, Beat 5 will overflow a 9:16 title line (`~18–28` chars/line). Do not shrink the type to fit one line. Drop the em-dash visually and stack it into two deliberate lines on a solid backdrop card:
   - Line 1: `Try Benchwork free today`
   - Line 2: `benchwork.example` (keep the domain unbroken on its own line)
3. **Blank `t=0` thumbnail / scroll-in loss:** Mobile feeds often display frame `0.00 s` as a paused thumbnail before autoplay starts. If Beat 1 begins at `opacity: 0`, the preview looks empty. Set the poster frame to `0.50 s` (settled hook), or start Beat 1 already visible at `t=0.00 s` with a short `8–16 px` settle instead of a fade from zero.
4. **Contrast collapse over light-mode UI footage:** Product clips frequently flash bright code editors or white dashboards, and phones are viewed in glare. Avoid bare light text or thin weights (`100–300`, which break under video compression). Use a consistent dark backing plate (`75–90%` opacity) or directional gradient scrim for Beats 1–4, a clean solid card for Beat 5, font weights `500–700`, and verify **≥ 3:1** contrast for large display type (**≥ 4.5:1** for the URL) against the brightest footage frame.
5. **Split attention without audio:** With sound off, text carries 100% of the message. Keep **one focal text zone at a time**—do not layer floating UI callout badges, animated tooltips, or auto-captions over these beats. During Beat 3 (`Flags risky diffs early`), avoid rapid scrolling in the background footage so `"diffs"` and the UI don't compete.
6. **Descender clipping and awkward line breaks:** Beats 1, 3, and 5 have descenders (`p`, `g`, `y`). If using `clip-path` or `overflow: hidden` mask wipes, keep `line-height >= 1.2` and add vertical mask padding so tails aren't sheared. Break lines by phrase (e.g., `Ship faster` / `without guesswork`, `Flags risky` / `diffs early`) to avoid single-word orphans.
7. **Web-rendered reduced motion & screen readers (if not baked MP4):** If built in CSS/HTML/Lottie, keep the intact phrase accessible (`aria-label` or `sr-only` with visual fragments `aria-hidden="true"`) and under `prefers-reduced-motion: reduce`, replace slides/wipes with calm opacity fades while keeping the exact clean hold durations above.
