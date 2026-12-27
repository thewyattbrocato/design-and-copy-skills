*Assumptions: adult audience, Latin script, sound-off 9:16 mobile feed (phone viewing distance), frame-based timeline, `prefers-reduced-motion` honored if web-delivered.*

## 15-Second Timing & Reading-Speed Plan

Total runtime: **15.00 s** (five beats + four `0.10 s` visual-breath gaps between cues so the eye registers each change). All CPS/WPM checks are calculated strictly on **clean readable hold** (after the last word settles, before exit starts).

| Beat | Copy | Chars / Words | Start–End | Total | Enter | Clean Hold | Exit | CPS (Hold) | WPM (Hold) | Status |
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---|
| 1 (Hook) | `"Ship faster without guesswork"` | 29 / 4 | `0.00–2.90 s` | `2.90 s` | `0.20 s` (`0.00–0.20`) | `2.55 s` (`0.20–2.75`) | `0.15 s` (`2.75–2.90`) | `11.4` | `94` | Pass (10–15 CPS display band) |
| *Gap* | *Visual breath* | — | `2.90–3.00 s` | `0.10 s` | — | — | — | — | — | — |
| 2 (Feature 1) | `"Automatic test summaries"` | 24 / 3 | `3.00–5.55 s` | `2.55 s` | `0.20 s` (`3.00–3.20`) | `2.20 s` (`3.20–5.40`) | `0.15 s` (`5.40–5.55`) | `10.9` | `82` | Pass |
| *Gap* | *Visual breath* | — | `5.55–5.65 s` | `0.10 s` | — | — | — | — | — | — |
| 3 (Feature 2) | `"Flags risky diffs early"` | 23 / 4 | `5.65–8.10 s` | `2.45 s` | `0.20 s` (`5.65–5.85`) | `2.10 s` (`5.85–7.95`) | `0.15 s` (`7.95–8.10`) | `11.0` | `114` | Pass |
| *Gap* | *Visual breath* | — | `8.10–8.20 s` | `0.10 s` | — | — | — | — | — | — |
| 4 (Feature 3) | `"Zero extra setup"` | 16 / 3 | `8.20–10.15 s` | `1.95 s` | `0.20 s` (`8.20–8.40`) | `1.60 s` (`8.40–10.00`) | `0.15 s` (`10.00–10.15`) | `10.0` | `113` | Pass |
| *Gap* | *Visual breath* | — | `10.15–10.25 s` | `0.10 s` | — | — | — | — | — | — |
| 5 (End card) | `"Try Benchwork free today — benchwork.example"` | 44 / 5* | `10.25–15.00 s` | `4.75 s` | `0.25 s` (`10.25–10.50`) | `4.35 s` (`10.50–14.85`) | `0.15 s` (`14.85–15.00`) | `10.1` | `69` | Pass (8–12 CPS URL/brand band + recall buffer) |

*\*Beat 5 counts `benchwork.example` as 1 word (4 words + 1 URL; em-dash excluded from word count, included in the 44-character count).*

### Pacing & Motion Notes
- **Clean-hold floor:** Every hold (`1.60–4.35 s`) sits well above the `~0.83 s` minimum readable cue floor.
- **Silent-viewing margin:** Beats 1–4 sit at `10.0–11.4 CPS` (lower end of the `10–15 CPS` kinetic display band), leaving margin for phone glancing and moving product UI behind the text.
- **Unfamiliar brand + URL buffer:** Beat 5 sits at `10.1 CPS` (inside the `8–12 CPS` band for unfamiliar proper nouns/URLs) and adds `~0.7 s` of recall buffer over a `12 CPS` baseline (`3.67 s`).
- **Stagger rule:** Animate each beat as a **whole block** or **line-by-line** (not character-by-character). If using line stagger (`60–100 ms`), keep the entire stagger inside the `Enter` window so all words are fully settled for the full `Clean Hold`.

---

## Risks for Phone Viewing (9:16, Sound Off)

1. **Platform UI chrome burying text:** On 9:16 feeds (Reels, Shorts, TikTok), overlays cover roughly the **top 14–19%** (header/search), **bottom 24–32%** (handle, caption, nav bar), and **right 16–20%** (like/comment/share rail). Keep all five beats strictly inside the central safe box (`~6–10%` left, `~16–20%` right, `~14–19%` top, `~24–32%` bottom) and verify against a mock-chrome overlay frame before export.
2. **End-card wrapping & URL readability:** At 44 characters, `"Try Benchwork free today — benchwork.example"` exceeds the comfortable `~18–28 chars/line` title width on a phone and will wrap awkwardly if set inline. Stack it deliberately on two lines—`"Try Benchwork free today"` above `"benchwork.example"` (dropping the em-dash)—over a **solid backdrop card** so the URL is effortless to read and remember.
3. **Contrast failure over bright product UI:** Bare light text disappears over white app screens, light-mode code diffs, or outdoor phone glare. Place Beats 1–4 on a consistent **semi-opaque backing plate/pill (75–90% opacity)** or localized gradient scrim meeting **>= 3:1** for large display type and **>= 4.5:1** for smaller text/URLs against the brightest frame. Avoid thin (`100–300`) font weights; start at `500–700` over video.
4. **Blank `t=0` frame & scroll-stop latency:** If Beat 1 starts at `opacity: 0` on frame `0.00 s`, feeds that pause on frame 0 show a blank thumbnail, and fast scrollers miss the hook. Export a clean **poster frame** with Beat 1 (or the end card) intact, or start Beat 1 already visible at `t=0` and keep the loop cut from `15.00 s` back to `0.00 s` clean.
5. **Line-break orphans & clipped descenders:** Narrow vertical screens easily orphan single words and slice descenders (`p`, `g`, `y` in *Ship, Flags, risky, early, Try, today, example*) inside tight `overflow: hidden` masks. Use deliberate phrase breaks (e.g., `Ship faster / without guesswork`, `Flags risky / diffs early`), set `line-height >= 1.2`, and pad mask containers vertically.
6. **Visual competition with product demo footage:** With audio off, the five beats carry 100% of the message. Keep **one focal text zone at a time**—do not layer extra corner badges, dense readable UI tooltips, or simultaneous bottom captions during these beats.
7. **Reduced motion & accessibility (if web-embedded):** Honor `prefers-reduced-motion: reduce` by replacing slides/wipes with static cuts or brief calm fades while keeping the exact same clean hold durations, and preserve intact text (`aria-label` / transcript) for assistive tech.
