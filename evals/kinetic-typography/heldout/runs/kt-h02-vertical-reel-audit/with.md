Assumptions: adult audience, Latin script, 9×16 vertical phone viewing (Reels/Shorts/TikTok), sound may be off, and system `prefers-reduced-motion` honored.

---

### 1. Reading-Speed & Timing Quantification

- **Copy length:** **114 characters** (including spaces), **17 words**.
- **Line wrap on 9×16:** At ~24–32 chars/line, this wraps to **4–5 lines** (well over the 2-line caption cap).
- **Target benchmark (captions over moving footage, phone):** ~15–17 CPS (~150–180 WPM, ceiling ~20 CPS) on **clean hold only**; display hooks over motion: ~10–15 CPS (~100–140 WPM).

| Metric | Calculation | Result | Verdict |
|---|---|---:|---|
| **Naive clean hold** (comment budget) | `3.50 s − 0.40 s enter − 0.60 s exit` | **`2.50 s`** | **45.6 CPS / 408 WPM** (~2.3×–3× too fast) |
| **Actual enter completion** (JS stagger) | `113 × 0.025 s + 0.30 s` | **`3.125 s`** | Final character lands *after* exit begins |
| **Exit start time** | `3.50 s − 0.60 s` | **`2.90 s`** | Exit starts `0.225 s` before text finishes |
| **Actual clean hold** | `2.90 s − 3.125 s` | **`−0.225 s`** | **Zero / negative clean hold** (even ignoring exit, `0.375 s` is below the `0.83 s` floor) |

#### Two ways to fix the timing budget

**Option A — Keep verbatim copy (split into 3 calm 2-line cues; total `8.60 s`):**

| Cue | Copy | Chars / Words | Enter | Clean Hold | Exit | Timestamps | Speed on Hold |
|---|---|---:|---:|---:|---:|---|---:|
| 1 | `"Most small teams lose almost half their week"` | 44 / 8 | 0.20 s | 2.80 s | 0.20 s | `0.00–3.20 s` | 15.7 CPS / 171 WPM |
| Gap | — | — | — | — | — | `3.20–3.30 s` | 0.10 s breath |
| 2 | `"chasing scattered updates across email threads"` | 46 / 6 | 0.20 s | 2.90 s | 0.20 s | `3.30–6.60 s` | 15.9 CPS / 124 WPM |
| Gap | — | — | — | — | — | `6.60–6.70 s` | 0.10 s breath |
| 3 | `"and stale spreadsheets."` | 23 / 3 | 0.20 s | 1.50 s | 0.20 s | `6.70–8.60 s` | 15.3 CPS / 120 WPM |

**Option B — Fixed `3.50 s` slot (cut copy to a single display hook):**
- `"Half the week lost to scattered updates"` (**39 chars / 7 words**)
- Enter `0.25 s` + Clean hold `3.05 s` + Exit `0.20 s` = `3.50 s` → **12.8 CPS / 138 WPM** (comfortable over moving footage).

---

### 2. Ranked Failures (Most to Least Severe)

1. **Unreadable pacing & negative clean hold (Critical)**
   - **Failure:** 114 characters in 3.5 s with a `3.125 s` character stagger and `0.6 s` exit leaves `−0.225 s` of clean hold (and `45.6 CPS / 408 WPM` even without the stagger). The `0.6 s` exit is also sluggish and steals hold time.
   - **Fix:** Split into 3 cues (Option A) or cut copy (Option B). Use whole-cue transitions (`0.20–0.25 s` enter, `0.15–0.20 s` exit) and size clean hold to ≤ 17 CPS.

2. **Contrast failure over sunlit outdoor b-roll (Critical)**
   - **Failure:** Bare `#ffffff` at `font-weight: 300` and `20px` has no backing plate or scrim. Over sunlit highlights it fails `>= 4.5:1` contrast, and video compression/motion blur erodes `300`-weight hairlines.
   - **Fix:** Place text on a semi-opaque dark plate (`rgba(12, 14, 18, 0.84)`) or verified directional scrim, raise weight to `500–600`, and scale font size relative to the 9×16 frame.

3. **9×16 platform safe-area collision (Critical)**
   - **Failure:** `bottom: 18px; left: 16px; right: 16px;` puts text directly under Reels/Shorts/TikTok bottom chrome (handle, description, audio bar, nav) and right-side action buttons.
   - **Fix:** Clear **~24–32% bottom**, **~16–20% right**, **~6–10% left**, and **~14–19% top**.

4. **Character-splitting breaks spaces, word wrapping, screen readers, and shaping (High)**
   - **Failure:**
     - `span` with `display: inline-block` collapses `' '` to zero width (`Mostsmallteamslose...`).
     - Splitting every letter without word wrappers breaks words mid-word across lines (`spreadsh` / `eets`).
     - 114 bare `<span>` nodes without `aria-label`/`.sr-only` + `aria-hidden="true"` make screen readers spell letter-by-letter.
     - Character splitting is the wrong unit for a 17-word caption, breaks kerning/ligatures, and destroys Arabic/Indic/shaped scripts.
   - **Fix:** Remove `text.split('')` entirely; animate the whole cue as one semantic block.

5. **Clipped descenders & colliding lines (High)**
   - **Failure:** `overflow: hidden` paired with `line-height: 0.95` and zero vertical padding slices off descenders (`g`, `p` in *chasing*, *updates*, *spreadsheets*) and collides stacked lines.
   - **Fix:** Use `line-height: 1.3` and pad any clipping container (`padding-block: 0.15em 0.25em`).

6. **Blank initial paint (`t=0`), no-JS failure, and undefined `@keyframes pop` (Medium-High)**
   - **Failure:** `<p class="line"></p>` is empty in HTML, JS sets `opacity: 0`, and `@keyframes pop` is never defined—so text is invisible at `t=0`, if JS fails/pauses, in poster frames, and permanently until `@keyframes pop` exists.
   - **Fix:** Render the first cue as visible semantic HTML by default; apply motion progressively.

7. **No `prefers-reduced-motion` support (Medium)**
   - **Failure:** Staggered pops and slide-outs run unconditionally for motion-sensitive users.
   - **Fix:** Under `@media (prefers-reduced-motion: reduce)`, remove slides/animations and swap cues cleanly at full contrast while keeping readable hold times intact.

---

### 3. Corrected HTML / CSS / JS (Option A: 3 Calm Cues)

```html
<div class="video-stage" aria-label="Vertical video overlay">
  <!-- Safe-zone caption lane: visible by default at t=0 and without JS -->
  <div class="caption-safe-zone" role="region" aria-live="polite" aria-atomic="true">
    <div class="caption-mask">
      <p class="caption-plate">Most small teams lose almost half their week</p>
    </div>
  </div>
</div>

<style>
  .video-stage {
    position: relative;
    aspect-ratio: 9 / 16;
    width: min(100vw, 420px);
    overflow: hidden;
    font-family: system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
  }

  /* 9:16 safe margins: clear bottom chrome (26%), right action rail (18%), left (7%) */
  .caption-safe-zone {
    position: absolute;
    inset-inline-start: 7%;
    inset-inline-end: 18%;
    bottom: 26%;
    pointer-events: none;
  }

  /* Extra vertical cushion so descenders (g, p, y) never clip */
  .caption-mask {
    overflow: hidden;
    padding-block: 0.15em 0.25em;
    margin-block: -0.15em -0.25em;
  }

  /* Visible by default; high-contrast plate (>12:1) over sunlit footage */
  .caption-plate {
    display: inline-block;
    margin: 0;
    padding: 0.35em 0.55em;
    border-radius: 0.35em;
    background: rgba(12, 14, 18, 0.84);
    color: #ffffff;
    font-size: clamp(18px, 4.8cqi, 24px);
    font-weight: 600;
    line-height: 1.3;
    text-wrap: balance;
    opacity: 1;
    transform: translateY(0);
    transition: opacity 0.2s ease-out, transform 0.2s ease-out;
  }

  .caption-plate.is-entering {
    opacity: 0;
    transform: translateY(0.35em);
  }

  .caption-plate.is-exiting {
    opacity: 0;
    transform: translateY(-0.25em);
    transition-duration: 0.18s;
    transition-timing-function: ease-in;
  }

  /* Reduced motion: remove translation and fades; preserve readable hold timing */
  @media (prefers-reduced-motion: reduce) {
    .caption-plate,
    .caption-plate.is-entering,
    .caption-plate.is-exiting {
      transition: none;
      transform: none;
    }
    .caption-plate.is-entering {
      opacity: 1;
    }
    .caption-plate.is-exiting {
      opacity: 0;
    }
  }
</style>

<script>
  const cues = [
    { text: "Most small teams lose almost half their week", holdMs: 2800 },
    { text: "chasing scattered updates across email threads", holdMs: 2900 },
    { text: "and stale spreadsheets.", holdMs: 1500 }
  ];

  const ENTER_MS = 200;
  const EXIT_MS = 180;
  const GAP_MS = 100;

  const el = document.querySelector(".caption-plate");
  const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const wait = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

  async function playCues() {
    for (let i = 0; i < cues.length; i++) {
      const { text, holdMs } = cues[i];
      el.textContent = text;
      el.classList.remove("is-exiting");

      if (!reducedMotion) {
        el.classList.add("is-entering");
        // Force style flush so the browser transitions from entering -> resting
        void el.offsetHeight;
        el.classList.remove("is-entering");
        await wait(ENTER_MS);
      }

      // Clean readable hold (measured strictly after enter finishes)
      await wait(holdMs);

      // Exit (keep final cue visible if holding on an end frame; otherwise clear)
      if (i < cues.length - 1) {
        el.classList.add("is-exiting");
        await wait(reducedMotion ? GAP_MS : EXIT_MS + GAP_MS);
      }
    }
  }

  playCues();
</script>
```

> If the video player supports native closed captions (WebVTT/SRT), prefer a toggleable caption track for the full spoken sentence and use the overlay only for a short 3–7 word visual hook (Option B) so you don't duplicate speech in two competing styles.
