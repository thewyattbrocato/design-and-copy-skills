*Assumptions: adult audience, Latin script, 9×16 vertical mobile video (phone viewing distance), sound may be off, CSS/web overlay, system `prefers-reduced-motion` honored.*

---

### Ranked Failures (Highest to Lowest Severity)

1. **Critical — Negative clean hold and impossible reading speed**
   - A 114-character / 17-word sentence is crammed into `3.5s` total with a `25ms/char` stagger. Even under the comment's timing (`2.5s` hold), it runs at **45.6 CPS / 408 WPM**; under the actual JS stagger, clean hold is **`-0.225s` (0 seconds)** because the exit starts before the final characters finish entering (full math below).
   - The `0.6s` slide-out is also overly slow (exits should be `0.15–0.30s`, faster than entrances) and steals reading time.

2. **Critical — Bare thin white text vanishes over bright sunlit b-roll**
   - `color: #ffffff; font-weight: 300; font-size: 20px;` has no backing plate, pill, or directional scrim. Over sunlit outdoor footage it fails contrast (`>= 4.5:1` for captions/small text; `>= 3:1` for large display type).
   - Weight `300` hairlines disintegrate under video compression and motion blur; over-video captions should start at `500–700` (or `400–600` on an opaque plate).

3. **Critical — Buried inside 9×16 platform UI chrome**
   - `bottom: 18px; left: 16px; right: 16px;` places text directly under Reels/Shorts/TikTok bottom chrome (**~24–32% bottom** for handle, caption, audio ticker, nav) and the right-side action rail (**~16–20% right**).
   - At `20px` across nearly full width, 114 characters also wrap into 4–5 dense lines instead of the 2-line caption cap (~24–32 chars/line in 9×16) and are undersized for phone viewing in bright glare.

4. **High — Character splitting breaks spaces, wrapping, screen readers, and shaping**
   - `text.split('')` puts every character in `display: inline-block`. In HTML/CSS, an `inline-block` `<span>` containing `" "` collapses to zero width, mashing words together (`Mostsmallteamslose...`).
   - Even if spaces were preserved, bare per-character `inline-block` spans break words mid-word across lines on wrap.
   - Screen readers announce 114 fragments instead of an intact phrase (no `aria-label` or `.sr-only` text, no `aria-hidden="true"` on visual fragments).
   - Character splitting breaks kerning/ligatures and completely corrupts Arabic, Indic, or other connected scripts if localized. Character reveals should be reserved for rare 1–3 word Latin accents (<= `250–350ms` total stagger), never a 17-word sentence.

5. **High — Tight mask shears off descenders and collides lines**
   - `overflow: hidden; line-height: 0.95;` with zero vertical padding clips descenders (`g`, `p`, `y` in `chasing`, `updates`, `spreadsheets`), clips ascenders/diacritics, and causes wrapped lines to collide vertically.

6. **Medium-High — Blank `t=0` / JS-dependent paint and missing animation definitions**
   - `<p class="line"></p>` is empty in HTML and every span starts at `opacity: 0`. If JS fails, pauses, or a poster/thumbnail is captured at `t=0`, the overlay renders blank.
   - `@keyframes pop` is referenced but never defined, and the `0.4s` fade-in / `0.6s` slide-out from the comment are unimplemented.

7. **Medium — No `prefers-reduced-motion` handling**
   - Users requesting reduced motion still receive 114 staggered animations and slide-out transitions instead of immediate, calm, full-contrast text with intact reading holds.

---

### Quantifying the Reading Speed Problem

- **Text length:** `114 characters` (including 16 spaces), `17 words`.
- **Formula (clean hold only):**
  - `CPS = characters / clean_hold_seconds`
  - `WPM = (words / clean_hold_seconds) * 60`
- **Benchmarks:**
  - Adult captions (Latin): up to **17–20 CPS / 160–180 WPM** (aim **15–17 CPS** over busy video).
  - Kinetic/display text over moving footage on phones: **10–15 CPS / 100–140 WPM** (add 20–40% hold margin for sound-off + glare).
  - Hold bounds: **~0.83s minimum**, **~7.0s maximum** per single cue.

| Scenario | Enter | Clean Hold | Exit | CPS | WPM | Verdict |
|---|---:|---:|---:|---:|---:|---|
| **Comment math** (`3.5s` total) | `0.40s` | `2.50s` | `0.60s` | **45.6** | **408** | **Fail** (~2.3–3× too fast) |
| **Actual JS stagger** (`113 × 0.025s + 0.30s`) | `3.125s` | **`-0.225s` (`0s`)** | `0.60s` (starts at `2.90s`) | **∞** | **∞** | **Fail** (exit begins before enter finishes) |
| **Single-cue target** (all 114 chars @ 15 CPS) | `0.25s` | `7.60s` | `0.20s` | `15.0` | `134` | **Exceeds 7.0s max single-cue hold** — must split or cut |

#### Compliant Timing Budgets

**Option A — Keep full text verbatim, split into 3 calm 9×16 cues (max 2 lines each):**

| Cue | Copy | Chars / Words | Window | Enter / Hold / Exit | CPS / WPM |
|---|---|---:|---|---|---:|
| 1 | `Most small teams lose almost half their week` | 44 / 8 | `0.00–3.50s` | `0.20s / 3.10s / 0.20s` | `14.2 CPS / 155 WPM` |
| *gap* | — | — | `3.50–3.60s` | `0.10s` breath | — |
| 2 | `chasing scattered updates across email threads` | 46 / 6 | `3.60–7.20s` | `0.20s / 3.20s / 0.20s` | `14.4 CPS / 113 WPM` |
| *gap* | — | — | `7.20–7.30s` | `0.10s` breath | — |
| 3 | `and stale spreadsheets.` | 23 / 3 | `7.30–9.50s` | `0.20s / 1.80s / 0.20s` | `12.8 CPS / 100 WPM` |

**Option B — Fit a single `3.5s` beat by cutting copy:**
- `"Half the week lost to scattered updates."` (40 chars, 7 words)
- `0.25s` enter + `3.05s` clean hold + `0.20s` exit = `3.50s` → **13.1 CPS / 138 WPM**.

---

### Corrected HTML / CSS / JS

This implementation uses Option A (3 calm, whole-block cues), keeps `t=0` visible without JS, clears 9×16 platform UI chrome, guarantees contrast over sunlit footage with a semi-opaque plate, protects descenders, preserves screen-reader access, and respects `prefers-reduced-motion`.

```html
<div class="video-stage">
  <!-- Safe-zone caption lane above 9x16 bottom chrome and clear of right action rail -->
  <div class="caption-lane" role="region" aria-live="polite" aria-atomic="true">
    <div class="caption-mask">
      <!-- First cue is present and visible by default (safe t=0 / no-JS fallback) -->
      <p class="caption-text">Most small teams lose almost half their week</p>
    </div>
  </div>
</div>

<style>
  .video-stage {
    position: relative;
    width: 100%;
    aspect-ratio: 9 / 16;
    overflow: hidden;
    background: #111;
    font-family: system-ui, -apple-system, sans-serif;
  }

  /* 9x16 safe margins: 8% left, 20% right (action rail), 28% bottom (caption/nav chrome) */
  .caption-lane {
    position: absolute;
    inset-inline-start: 8%;
    inset-inline-end: 20%;
    inset-block-end: 28%;
    pointer-events: none;
  }

  /* Padded mask so ascenders/descenders never shear during subtle rise */
  .caption-mask {
    overflow: hidden;
    padding-block: 0.15em 0.25em;
    margin-block: -0.15em -0.25em;
  }

  /* High-contrast plate (>= 4.5:1 even over sunlit footage) + legible phone size & weight */
  .caption-text {
    display: inline-block;
    margin: 0;
    padding: 0.35em 0.6em;
    border-radius: 0.35em;
    background: rgba(15, 18, 24, 0.86);
    color: #ffffff;
    font-size: clamp(20px, 5.2cqi, 34px);
    font-weight: 600;
    line-height: 1.3;
    text-wrap: balance;
    opacity: 1;
    transform: translateY(0);
  }

  @media (prefers-reduced-motion: no-preference) {
    .caption-text.is-entering {
      animation: caption-in 200ms cubic-bezier(0.22, 1, 0.36, 1) both;
    }
    .caption-text.is-exiting {
      animation: caption-out 200ms ease-in both;
    }
  }

  @keyframes caption-in {
    from {
      opacity: 0;
      transform: translateY(0.4em);
    }
    to {
      opacity: 1;
      transform: translateY(0);
    }
  }

  @keyframes caption-out {
    from {
      opacity: 1;
      transform: translateY(0);
    }
    to {
      opacity: 0;
      transform: translateY(-0.25em);
    }
  }

  /* Reduced motion: no slides or staggers; keep readable holds at full contrast */
  @media (prefers-reduced-motion: reduce) {
    .caption-text.is-entering,
    .caption-text.is-exiting {
      animation: none;
      transform: none;
      opacity: 1;
    }
  }
</style>

<script>
  const cues = [
    { text: "Most small teams lose almost half their week", enter: 200, hold: 3100, exit: 200 },
    { text: "chasing scattered updates across email threads", enter: 200, hold: 3200, exit: 200 },
    { text: "and stale spreadsheets.", enter: 200, hold: 1800, exit: 200 }
  ];
  const GAP_MS = 100;

  const el = document.querySelector(".caption-text");
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

  async function runCues() {
    for (let i = 0; i < cues.length; i++) {
      const cue = cues[i];
      el.textContent = cue.text;
      el.classList.remove("is-exiting", "is-entering");

      if (!reduceMotion) {
        void el.offsetWidth; // restart animation cleanly
        el.classList.add("is-entering");
        await sleep(cue.enter);
      }

      // Clean readable hold (uninterrupted)
      await sleep(cue.hold);

      // Exit (keep final cue visible on last frame if desired, or exit cleanly)
      if (i < cues.length - 1) {
        if (!reduceMotion) {
          el.classList.remove("is-entering");
          el.classList.add("is-exiting");
          await sleep(cue.exit);
        }
        await sleep(GAP_MS);
      }
    }
  }

  runCues();
</script>
```

**Note on container units:** add `container-type: inline-size;` to `.video-stage` if you want `5.2cqi` to scale strictly relative to the 9×16 player width rather than the viewport.
