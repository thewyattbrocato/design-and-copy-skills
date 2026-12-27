### Ranked Issues (Highest to Lowest Severity)

#### P0 — Breaks Rendering or Legibility Completely

1. **All word spaces collapse & words break mid-word**
   - `text.split('')` puts every space into `<span> </span>` with `display: inline-block;`. Under default `white-space: normal`, leading/trailing whitespace inside an `inline-block` collapses to **0px width**, turning the sentence into `Mostsmallteamslosealmosthalftheirweek...`.
   - Because each character is an independent `inline-block`, the browser can wrap lines mid-word (`spreadsh` / `eets`).

2. **Near-zero contrast over bright sunlit b-roll**
   - Pure white (`#ffffff`) at `font-weight: 300` with no background pill, gradient scrim, outline, or shadow over sunlit outdoor footage drops contrast to ~1:1–1.5:1 (WCAG AA requires ≥ 4.5:1 for normal text, ≥ 3:1 for large bold text).
   - Thin `300`-weight strokes also wash out under H.264/HEVC 4:2:0 chroma subsampling and mobile downscaling.

3. **Vertical short-form safe-zone collision**
   - `bottom: 18px; right: 16px;` places the caption directly behind TikTok, Instagram Reels, and YouTube Shorts UI chrome:
     - **Bottom ~20–35%** is covered by username, post caption, audio ticker, and nav bar.
     - **Right ~12–18%** is covered by the like/comment/share/profile rail.

4. **Impossible reading speed + animation/exit collision**
   - The 114-character line is ~2×–3× faster than comfortable reading speed, and the per-character stagger (`3.125s`) doesn't even finish before the `0.6s` slide-out begins at `2.9s` (quantified below).

5. **Missing `@keyframes pop` and unimplemented enter/exit animations**
   - Every `<span>` starts at `opacity: 0` and references `animation: pop ...`, which isn't defined—leaving the entire caption invisible unless defined elsewhere.
   - The `0.4s` fade-in and `0.6s` slide-out described in the comment aren't implemented on `.caption-box` or `.line`.

---

#### P1 — Severe Visual & Readability Defects

6. **Vertical text clipping & line overlap**
   - `line-height: 0.95` causes lines to overlap vertically (ascenders collide with descenders).
   - Paired with `overflow: hidden` and `margin: 0` (no vertical padding), descenders (`p`, `g`) on the bottom line, ascenders on the top line, and any vertical `pop` transform get sliced off.

7. **Undersized, unscaled typography & missing `font-family`**
   - Fixed `20px` is microscopic if rendered at 1080×1920 (needs ~48–64px) and wraps 114 characters into 4–5 dense lines on a mobile viewport (short-form overlays should stay at **1–2 lines**).
   - No `font-family` is declared, falling back to the renderer's default serif.

---

#### P2 — UX, Performance & Accessibility

8. **Per-character animation hurts reading fluency**
   - Viewers read by recognizing word shapes (saccades), not letter-by-letter; animating 114 characters individually creates visual flicker and delays comprehension. Word-level or short-phrase reveals read much faster.

9. **Accessibility, reduced motion & DOM hygiene**
   - Splitting into 114 `<span>`s makes screen readers stutter or spell letters unless the container provides `aria-label` and animated spans use `aria-hidden="true"`.
   - No `@media (prefers-reduced-motion: reduce)` fallback.
   - Calling `el.appendChild(s)` 114 times in a loop causes unnecessary DOM mutations (batch with `DocumentFragment`), and inline `style` attributes prevent clean responsive overrides.

---

### Quantified Reading Speed & Timing Problem

**Copy metrics:** `17 words`, `114 characters` (98 letters + 16 spaces).  
**Target benchmark for mobile video captions:** **14–17 characters/sec (CPS)** (~150–180 WPM).

| Window | Duration | Effective Rate | vs. 17 CPS Cap |
| :--- | :--- | :--- | :--- |
| Gross display (`3.5s` total) | `3.50s` | **32.6 CPS** / **291 WPM** | **1.9× too fast** |
| Net hold (`3.5s − 0.4s − 0.6s`) | `2.50s` | **45.6 CPS** / **408 WPM** | **2.7× too fast** |
| After last char pops in (`3.5s − 3.125s`) | `0.375s` | — | Unreadable |
| Before slide-out starts (`2.9s − 3.125s`) | **`−0.225s`** | — | **Negative hold** |

**Stagger math:**
- Last character index is `i = 113` → delay is `113 × 0.025s = 2.825s` → finishes `pop` at `2.825s + 0.3s = 3.125s`.
- With a `0.6s` slide-out inside a `3.5s` total window, the exit begins at `2.90s`—meaning the final 9 characters (`"eadsheets"`, `i = 105..113`) are still animating in **after** the caption starts sliding out.

**Two ways to fix the pacing:**
1. **Keep the full sentence → chunk into 3 beats over ~7.0s total** (~16.3 CPS overall, 1–2 lines per beat):
   - Beat 1 (`2.6s`): `"Most small teams lose almost half their week"` (44 chars → 16.9 CPS)
   - Beat 2 (`1.8s`): `"chasing scattered updates"` (25 chars → 13.9 CPS)
   - Beat 3 (`2.6s`): `"across email threads and stale spreadsheets"` (43 chars → 16.5 CPS)
2. **Hard-locked to a `3.5s` shot → cut copy to ≤ 48 characters** (~2.7s hold after `0.25s` in + `0.35s` out = ~17 CPS), e.g.:  
   `"Small teams lose half their week chasing updates."` (49 chars, 8 words).

---

### Corrected HTML / CSS / JS

This implementation fixes all nine issues: 9:16 safe zones, container-relative typography (`cqw`) that scales cleanly from mobile preview to 1080×1920 export, high-contrast pill + shadow for sunlit footage, word-level animation with preserved spaces, complete enter/exit `@keyframes`, multi-beat timing, and accessibility.

```html
<div class="video-stage">
  <!-- Safe-zone caption overlay -->
  <div class="caption-box" role="status" aria-live="polite">
    <p class="caption-line"></p>
  </div>
</div>

<style>
  /* 9:16 stage so typography & safe zones scale identically at 390px or 1080×1920 */
  .video-stage {
    position: relative;
    aspect-ratio: 9 / 16;
    width: 100%;
    max-width: 1080px;
    container-type: inline-size;
    overflow: hidden;
  }

  .caption-box {
    position: absolute;
    /* Clears TikTok/Reels/Shorts bottom UI (~25%) and right action rail (~16%) */
    bottom: 26%;
    left: 6%;
    right: 16%;
    display: flex;
    justify-content: center;
    pointer-events: none;
    opacity: 0;
  }

  .caption-box.is-entering {
    animation: box-in 0.25s cubic-bezier(0.22, 1, 0.36, 1) forwards;
  }

  .caption-box.is-exiting {
    animation: box-out 0.35s ease-in forwards;
  }

  .caption-line {
    margin: 0;
    padding: 0.45em 0.7em;
    max-width: 100%;
    /* High-contrast pill for bright sunlit b-roll */
    background: rgba(10, 12, 16, 0.8);
    backdrop-filter: blur(6px);
    -webkit-backdrop-filter: blur(6px);
    border-radius: 0.35em;
    box-shadow: 0 4px 18px rgba(0, 0, 0, 0.35);

    /* Bold, legible, compression-safe typography */
    font-family: Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    font-weight: 700;
    font-size: clamp(18px, 5.2cqw, 56px);
    line-height: 1.25;
    letter-spacing: -0.01em;
    color: #ffffff;
    text-align: center;
    text-shadow: 0 1px 2px rgba(0, 0, 0, 0.6);
    text-wrap: balance;
  }

  /* Word-level tokens: spaces stay intact and words never split mid-word */
  .caption-word {
    display: inline-block;
    white-space: nowrap;
    opacity: 0;
    transform: translateY(0.25em) scale(0.96);
    animation: word-pop 0.22s cubic-bezier(0.22, 1, 0.36, 1) forwards;
  }

  @keyframes box-in {
    from { opacity: 0; transform: translateY(10px); }
    to   { opacity: 1; transform: translateY(0); }
  }

  @keyframes box-out {
    from { opacity: 1; transform: translateY(0); }
    to   { opacity: 0; transform: translateY(-10px); }
  }

  @keyframes word-pop {
    from { opacity: 0; transform: translateY(0.25em) scale(0.96); }
    to   { opacity: 1; transform: translateY(0) scale(1); }
  }

  @media (prefers-reduced-motion: reduce) {
    .caption-box.is-entering,
    .caption-box.is-exiting,
    .caption-word {
      animation: none;
      opacity: 1;
      transform: none;
    }
  }
</style>

<script>
  // Chunked into 3 readable beats (~15–17 CPS, 1–2 lines each)
  const beats = [
    { text: "Most small teams lose almost half their week", durationMs: 2600 },
    { text: "chasing scattered updates", durationMs: 1800 },
    { text: "across email threads and stale spreadsheets", durationMs: 2600 },
  ];

  const EXIT_MS = 350;
  const WORD_STAGGER_S = 0.08; // ~80ms/word keeps reveal snappy and well under exit time

  const box = document.querySelector(".caption-box");
  const line = document.querySelector(".caption-line");

  function renderBeat(text) {
    line.textContent = "";
    line.setAttribute("aria-label", text);

    const frag = document.createDocumentFragment();
    const words = text.split(" ");

    words.forEach((word, i) => {
      const span = document.createElement("span");
      span.className = "caption-word";
      span.setAttribute("aria-hidden", "true");
      span.textContent = word;
      span.style.animationDelay = `${i * WORD_STAGGER_S}s`;
      frag.appendChild(span);

      // Preserve real collapsible spaces between words
      if (i < words.length - 1) {
        frag.appendChild(document.createTextNode(" "));
      }
    });

    line.appendChild(frag);
  }

  async function playBeats(items) {
    const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

    for (const beat of items) {
      renderBeat(beat.text);
      box.classList.remove("is-exiting");
      void box.offsetWidth; // restart CSS animation cleanly
      box.classList.add("is-entering");

      await sleep(Math.max(0, beat.durationMs - EXIT_MS));

      box.classList.remove("is-entering");
      box.classList.add("is-exiting");
      await sleep(EXIT_MS);
    }
  }

  playBeats(beats);
</script>
```

### Key Takeaways
- **Always tokenize by word, not character**, and insert real text-node spaces between word spans so spacing and wrapping behave naturally.
- **Treat sunlit footage as worst-case `#ffffff` background**: a dark translucent pill (`rgba(10, 12, 16, 0.8)`) + `font-weight: 700` guarantees contrast regardless of what passes behind the text.
- **Budget animation inside reading time**: word stagger should finish in the first ~20–30% of a beat so the viewer has a clean static hold to read before the exit starts.
