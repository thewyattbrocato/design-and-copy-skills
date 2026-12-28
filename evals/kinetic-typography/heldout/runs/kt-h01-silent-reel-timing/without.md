### 1. On-Screen Timing Plan (15.00s Total, 9:16 Loop)

All timestamps use `0.10s` increments so every cut and keyframe lands on an exact integer frame at both 30 fps and 60 fps.

| Beat | Role | On-Screen Copy | Start – End | Enter | Clean Readable Hold | Exit | Total |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | Hook | `Ship faster without guesswork` | `0.00s – 2.90s` | `0.00s – 0.30s` (0.30s) | `0.30s – 2.60s` (2.30s) | `2.60s – 2.90s` (0.30s) | **2.90s** |
| **2** | Feature 1 | `Automatic test summaries` | `2.90s – 5.60s` | `2.90s – 3.20s` (0.30s) | `3.20s – 5.30s` (2.10s) | `5.30s – 5.60s` (0.30s) | **2.70s** |
| **3** | Feature 2 | `Flags risky diffs early` | `5.60s – 8.40s` | `5.60s – 5.90s` (0.30s) | `5.90s – 8.10s` (2.20s) | `8.10s – 8.40s` (0.30s) | **2.80s** |
| **4** | Feature 3 | `Zero extra setup` | `8.40s – 10.70s` | `8.40s – 8.70s` (0.30s) | `8.70s – 10.40s` (1.70s) | `10.40s – 10.70s` (0.30s) | **2.30s** |
| **5** | End Card | `Try Benchwork free today — benchwork.example` | `10.70s – 15.00s` | `10.70s – 11.10s` (0.40s) | `11.10s – 14.70s` (3.60s) | `14.70s – 15.00s` (0.30s) | **4.30s** |

**Loop & transition notes:**
- **Frame `0.00s`:** Do not start from a blank screen. Keep the product visual live at `0.00s` and start Beat 1 already partially in (or snap in fast over `0.30s`) so the auto-playing thumbnail/first frame stops the scroll.
- **Loop seam (`14.70s → 0.00s`):** Use the `0.30s` exit on Beat 5 to clear the end card back to the base product frame so the jump from `15.00s` to `0.00s` reads as a clean restart rather than a harsh pop.

---

### 2. Reading Speed Check

**Benchmark for silent mobile video:** Target **≤ 2.5 words/sec (150 WPM)** and **≤ 15 chars/sec (CPS)** during the **clean hold** alone (ignoring enter/exit motion), with a minimum hold floor of **~1.5s** for short titles so viewers have time to look between the headline and the product UI.

| Beat | Words / Chars (incl. spaces) | Clean Hold | Reading Speed (Hold Only) | Verdict & Pacing Notes |
| :--- | :--- | :--- | :--- | :--- |
| **1. Hook** | 4 words / 29 chars | `2.30s` | **1.74 WPS** (104 WPM) · **12.6 CPS** | **Pass.** Cold viewers lose ~0.5s stopping their scroll and focusing; the remaining ~1.8s still reads at a comfortable 2.2 WPS. |
| **2. Feature 1** | 3 words / 24 chars | `2.10s` | **1.43 WPS** (86 WPM) · **11.4 CPS** | **Pass.** Longer words (*Automatic*, *summaries*) plus glancing at the UI summary visual justify the 2.10s hold. |
| **3. Feature 2** | 4 words / 23 chars | `2.20s` | **1.82 WPS** (109 WPM) · **10.5 CPS** | **Pass.** Leaves enough dwell time to spot the highlighted risky diff in the product mockup. |
| **4. Feature 3** | 3 words / 16 chars | `1.70s` | **1.76 WPS** (106 WPM) · **9.4 CPS** | **Pass.** Shortest beat creates a punchy rhythmic acceleration right before the end card without dipping below the ~1.5s dwell floor. |
| **5. End Card** | 6 units\* / 44 chars | `3.60s` | **1.67 WPS** (100 WPM) · **12.2 CPS** | **Pass.** \*Counting `benchwork.example` as ~2 word-equivalents of reading effort. Gives viewers time to read the CTA, register the domain, and screenshot or tap. |

---

### 3. Risks for Phone Viewing (9:16, Sound Off)

1. **Platform UI chrome covering text (Safe Zones):** Reels, TikTok, Shorts, and mobile LinkedIn/X overlay captions, handles, and CTA buttons across the bottom ~20–25%, action icons along the right ~15%, and status/search bars across the top ~10–14%. Keep all five text beats inside the central safe zone (roughly top 15%–65% of the frame, with generous horizontal margins).
2. **Scroll-past on a blank or slow Frame 0:** Without audio to hook attention, a fade-in from solid color at `0.00s` looks broken or slow in a feed. Ensure the product visual is visible immediately at `0.00s` and Beat 1 is legible by `0.30s`.
3. **Split visual attention (text vs. product UI):** Viewers cannot listen to a voiceover while watching the UI—they have to read the copy *and* inspect the product with their eyes sequentially. Keep the text locked to one consistent anchor area (e.g., upper third) and run the product animation below it so the eye doesn't hunt around the screen on every beat.
4. **Beat 5 line-wrapping & domain legibility:** `"Try Benchwork free today — benchwork.example"` is 44 characters—too wide for a single line at mobile-readable type sizes. Split it into a two-level stack (`Try Benchwork free today` as headline, `benchwork.example` on its own line below in a distinct weight/pill) and drop the em-dash, which adds visual clutter on small screens.
5. **No audio cues for beat transitions:** Without sound design (whooshes, hits, music downbeats), subtle cross-fades can cause viewers to miss that the copy changed. Pair each text enter with a clear visual state change in the product UI (e.g., a card expanding, a red/amber diff flag lighting up, a checkmark) so the beat change registers peripherally.
6. **Small-screen contrast & video compression:** Thin font weights, low-contrast text over moving UI, and fast motion blur degrade badly under aggressive social-feed re-encoding. Use a bold/semibold sans-serif, high contrast (e.g., solid scrim/backdrop behind text), and crisp `0.30s` eased moves without heavy motion blur.
7. **Mid-loop entry:** Many mobile feeds auto-loop or catch viewers mid-scroll, meaning someone may first see Beat 3 or Beat 4. Each feature line already works as a standalone statement, which helps—just ensure the brand name (`Benchwork`) or a small persistent logo mark is visible if you want mid-clip viewers to know who the product is before Beat 5.
