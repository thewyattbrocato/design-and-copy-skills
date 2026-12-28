*Assumptions: adult audience, Latin script, 9×16 phone-distance vertical video, sound may be off, CSS/web overlay with `prefers-reduced-motion` honored.*

### Ranked Defects

1. **Critical — Impossible reading speed and negative clean hold (`3.5s` total, `0.00s` settled)**
   - **Nominal hold (ignoring stagger):** `114` characters (including spaces) / `17` words in `3.50 s` total minus `0.40 s` enter and `0.60 s` exit leaves **`2.50 s`** of hold → **`45.6 CPS` / `408 WPM`**. That is more than double the adult caption ceiling (~17–20 CPS / 160–180 WPM) and 3×–4.5× the display-over-motion target (~10–15 CPS / 100–140 WPM).
   - **Actual hold (including the JS stagger):** `114` characters (`i = 0..113`) at `0.025 s` stagger + `0.30 s` `pop` animation means the final character does not settle until `113 × 0.025 + 0.30 = 3.125 s`. The `0.60 s` slide-out begins at `3.50 - 0.60 = 2.90 s`—**`0.225 s` before the last letter finishes entering**. Actual clean readable hold is **`0.00 s` (`-0.225 s` overlap)**.
   - **Line-count overflow:** At phone-readable 9×16 widths (~24–32 chars/line), 114 characters wraps to **4–5 lines**, exceeding the 2-line caption cap.

2. **Critical — Buried behind 9×16 platform UI (`bottom: 18px; left: 16px; right: 16px`)**
   - Vertical feeds (TikTok, Reels, Shorts) cover roughly the **bottom 24–32%** (handle, description, audio ticker, nav bar) and **right 16–20%** (like/comment/share rail). `bottom: 18px` and `right: 16px` place the text directly underneath platform chrome.

3. **Critical — Contrast failure and hairline weight over bright sunlit b-roll**
   - Bare `#ffffff` text with no dark backing plate or directional scrim vanishes over sunlit outdoor footage (fails >= 4.5:1 for captions / >= 3:1 for large display type on bright frames).
   - `font-weight: 300` at `20px` gets eroded by video compression, motion blur, and phone glare. Over video, use `font-weight: 500–700` (or `400–600` on a solid/semi-opaque plate) and larger phone-legible sizing.

4. **High — Per-character `inline-block` splitting collapses spaces, breaks wrapping, and ruins accessibility**
   - **Space collapse bug:** `text.split('')` puts each `' '` inside `<span style="display:inline-block"> </span>`. A standalone space inside an `inline-block` collapses to zero width, visually smashing the sentence into `Mostsmallteamslosealmosthalftheirweek...`.
   - **Mid-word breaks & kerning:** Standalone character boxes wrap mid-word on narrow screens, break kerning/ligatures, and shatter shaped/RTL scripts if localized.
   - **Screen readers:** 114 bare `<span>` nodes without `aria-label` + `aria-hidden="true"` (or `.sr-only`) cause assistive tech to read letter-by-letter. Character-by-character motion does not belong on a 17-word sentence; use whole-block or cue-level transitions.

5. **High — Tight `overflow: hidden` mask clips descenders (`line-height: 0.95`)**
   - `line-height: 0.95` inside `overflow: hidden` with zero vertical padding slices descenders (`g`, `p` in *chasing*, *updates*, *spreadsheets*) and causes wrapped lines to collide vertically.

6. **High — Blank `t=0` / no-JS failure and undefined keyframes**
   - `<p class="line"></p>` is empty in the HTML and every injected `<span>` starts at `opacity: 0`. If JS fails, pauses, or a poster/thumbnail is captured at `t=0`, the overlay is blank. `@keyframes pop` is also undefined in the snippet.

7. **Medium — Missing `prefers-reduced-motion` handling**
   - No `@media (prefers-reduced-motion: reduce)` rule to strip slide/pop motion and render immediate, full-contrast text while keeping readable cue timing intact.

---

### Reading-Speed Quantification & Timing Budget

| Metric | Current Code (Nominal) | Current Code (Actual w/ Stagger) | Target (Calm 9×16 Captions) | Target (Kinetic Display over Motion) |
|---|---:|---:|---:|---:|
| Characters / Words | 114 chars / 17 words | 114 chars / 17 words | <= 60–64 chars (max 2 lines) | ~25–42 chars (1–2 short lines) |
| Enter | 0.40 s | 3.125 s (`113 × 0.025 + 0.30`) | 0.15–0.25 s | 0.20–0.35 s |
| Clean Hold | 2.50 s | **0.00 s** (exit starts 0.225 s early) | 15–17 CPS (busy/phone) | 10–15 CPS |
| Exit | 0.60 s | 0.60 s | 0.15–0.20 s | 0.15–0.25 s |
| Speed on Clean Hold | **45.6 CPS / 408 WPM** | **∞ (unreadable)** | ~15–17 CPS (~140–170 WPM) | ~10–15 CPS (~100–140 WPM) |

Because 114 characters needs `~6.7–7.6 s` of clean hold on its own (and exceeds 2 lines in 9×16), pick one of two fixes:

- **Option A — Keep full meaning as 2 calm bottom-safe caption cues (`7.45 s` total):**
  - **Cue 1 (`0.00–3.25 s`):** `"Most small teams lose almost half their week"` (44 chars, 8 words) → `0.20 s` enter + `2.90 s` hold + `0.15 s` exit = `3.25 s` (`15.2 CPS` / `166 WPM`).
  - **Gap (`3.25–3.35 s`):** `0.10 s` breath.
  - **Cue 2 (`3.35–7.45 s`):** `"chasing scattered updates across email and spreadsheets."` (56 chars, 7 words; or original 59 chars) → `0.20 s` enter + `3.75 s` hold + `0.15 s` exit = `4.10 s` (`14.9 CPS` / `112 WPM`).
- **Option B — Fit the original `3.50 s` beat as a concise kinetic callout:**
  - Trim copy to `"Half the week lost to scattered updates"` (39 chars, 7 words) → `0.25 s` enter + `3.05 s` hold + `0.20 s` exit = `3.50 s` (`12.8 CPS` / `138 WPM`).

---

### Corrected HTML / CSS / JS

This pattern keeps semantic text visible in the DOM at `t=0`, eliminates character splitting, clears 9×16 chrome, guarantees contrast over bright sunlit footage with a semi-opaque plate, protects descenders, honors `prefers-reduced-motion`, and sequences the two-cue split cleanly:

```html
<div class="video-frame">
  <div class="caption-safe-zone" role="region" aria-label="Video captions">
    <!-- Visible at t=0 if JS does not run; JS swaps cues cleanly -->
    <p class="caption-plate" id="caption-line">
      Most small teams lose almost half their week
    </p>
  </div>
</div>

<style>
  .video-frame {
    position: relative;
    aspect-ratio: 9 / 16;
    width: min(100vw, 420px);
    overflow: hidden;
  }

  /* 9:16 safe margins: clear bottom chrome (28%), right action rail (18%), left edge (8%) */
  .caption-safe-zone {
    position: absolute;
    left: 8%;
    right: 18%;
    bottom: 28%;
    /* Extra vertical room so descenders/ascenders never clip */
    padding-block: 0.15em 0.25em;
    pointer-events: none;
  }

  .caption-plate {
    display: inline-block;
    margin: 0;
    padding: 0.4em 0.65em;
    border-radius: 0.35em;
    /* High contrast (>= 12:1) even over bright sunlit outdoor b-roll */
    background: rgba(14, 17, 22, 0.84);
    color: #ffffff;
    font-family: system-ui, -apple-system, sans-serif;
    font-weight: 600;
    font-size: clamp(18px, 4.8vw, 24px);
    line-height: 1.3;
    text-wrap: balance;
    opacity: 1;
    transform: translateY(0);
  }

  @media (prefers-reduced-motion: no-preference) {
    .caption-plate.is-entering {
      animation: caption-in 0.2s cubic-bezier(0.22, 1, 0.36, 1) both;
    }

    .caption-plate.is-exiting {
      animation: caption-out 0.15s ease-in forwards;
    }
  }

  @keyframes caption-in {
    from {
      opacity: 0;
      transform: translateY(10px);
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
      transform: translateY(-6px);
    }
  }

  /* Reduced motion: immediate full-contrast swap, no translation */
  @media (prefers-reduced-motion: reduce) {
    .caption-plate.is-entering,
    .caption-plate.is-exiting {
      animation: none;
      transform: none;
    }
    .caption-plate.is-exiting {
      opacity: 0;
    }
  }
</style>

<script>
  const el = document.getElementById('caption-line');

  // Split into 2 balanced, <= 2-line cues with explicit enter / clean hold / exit budgets
  const cues = [
    {
      text: 'Most small teams lose almost half their week',
      enterMs: 200,
      holdMs: 2900, // 44 chars / 2.90s = 15.2 CPS
      exitMs: 150,
    },
    {
      text: 'chasing scattered updates across email and spreadsheets.',
      enterMs: 200,
      holdMs: 3750, // 56 chars / 3.75s = 14.9 CPS
      exitMs: 150,
    },
  ];

  const gapMs = 100;
  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  function playCue(index) {
    if (index >= cues.length) return;
    const cue = cues[index];

    el.textContent = cue.text;
    el.classList.remove('is-exiting', 'is-entering');
    if (!reducedMotion) {
      void el.offsetWidth; // restart CSS animation cleanly
      el.classList.add('is-entering');
    }

    const visibleMs = (reducedMotion ? 0 : cue.enterMs) + cue.holdMs;
    setTimeout(() => {
      el.classList.remove('is-entering');
      el.classList.add('is-exiting');

      setTimeout(() => {
        playCue(index + 1);
      }, (reducedMotion ? 0 : cue.exitMs) + gapMs);
    }, visibleMs);
  }

  playCue(0);
</script>
```

### Verification Checklist Before Export
- Check `t=0`, settled hold, and cue transition at 360–390 px mobile width with a 9×16 platform UI chrome overlay to confirm zero overlap.
- Scrub to the brightest sunlit frame behind the plate and verify text contrast stays >= 4.5:1.
- Confirm descenders (`g`, `p`) clear the plate padding and no single-word orphans appear on line 2.
- Toggle `prefers-reduced-motion: reduce` and verify cues swap cleanly with the full hold intact.
