### Ranked Issues (Highest to Lowest Severity)

#### P0 — Showstoppers (Broken or Unreadable)

1. **Spaces collapse and words break mid-word (`split('')` + `display: inline-block`)**
   - Putting `' '` inside `<span style="display:inline-block"> </span>` collapses each space to `0px` width in HTML/CSS. The sentence renders as `Mostsmallteamslosealmosthalftheirweek...`.
   - Even if spaces were preserved (`white-space: pre`), per-character `inline-block` elements allow line breaks in the middle of words (`spread` / `sheets`) and destroy font kerning and ligatures.

2. **Zero contrast over bright sunlit footage (`#ffffff` + `font-weight: 300`, no backing)**
   - Thin light-weight white text with no dark scrim, backdrop, stroke, or shadow drops toward a 1:1 contrast ratio against sunlit highlights and degrades further under H.264/HEVC 4:2:0 video compression.

3. **Platform UI safe-zone collision (`bottom: 18px; left: 16px; right: 16px`)**
   - On 9:16 vertical platforms (TikTok, Reels, YouTube Shorts), the bottom ~20–25% is covered by account/caption/audio UI, and the right ~12–15% is covered by like/comment/share buttons. Anchoring at `bottom: 18px; right: 16px` places the text directly behind native chrome.

4. **Impossible timing and negative dwell time (`3.5s` total vs. `114` staggered chars)**
   - The exit animation starts **before** the last character finishes animating in, leaving **0 seconds** where the full sentence is readable on screen (exact math below).

5. **Missing `@keyframes pop` and unimplemented enter/exit lifecycle**
   - `@keyframes pop` is never defined—if absent from the stylesheet, every `<span>` stays stuck at `opacity: 0` permanently.
   - The `0.4s` fade-in and `0.6s` slide-out described in the comment are not implemented anywhere in CSS or JS.

#### P1 — Severe Legibility & Clipping

6. **Vertical line collision and glyph clipping (`line-height: 0.95` + `overflow: hidden`)**
   - `line-height: 0.95` forces wrapped lines to collide vertically (descenders on line 1 crash into ascenders on line 2).
   - Paired with `overflow: hidden` and zero padding, top ascenders, bottom descenders (`g, p, y`), and any scale/translate motion in `pop` get clipped at the container edge.

7. **Undersized, unspecified typography (`font-size: 20px`, no `font-family`)**
   - On a standard 1080×1920 video render canvas, `20px` is ~1% of frame height (illegible on a phone; 1080×1920 captions typically need `52–68px`). Even on a 390×844 CSS viewport, `20px` at weight `300` over moving b-roll is too weak.
   - Omitting `font-family` falls back to the browser default (often Times New Roman).

#### P2 — Performance & Robustness

8. **114 animated DOM nodes and unsafe string splitting**
   - Animating 114 separate `<span>` nodes creates unnecessary layout/compositor overhead when word-level or phrase-level animation reads faster and looks cleaner.
   - `text.split('')` splits UTF-16 code units, which corrupts emojis, surrogate pairs, or combining marks if ever added.

---

### Reading Speed & Timing Breakdown

- **Copy length:** **17 words / 114 characters** (including spaces).
- **Animation timeline collision:**
  - Last character index = `113` → starts at `113 × 0.025s = 2.825s`.
  - Finishes its `0.3s` `pop` animation at **`3.125s`**.
  - `0.6s` slide-out must start at `3.5s − 0.6s = 2.900s`.
  - **Result:** The exit starts **`0.225s` before the final letters finish appearing** (**0.0s** full-sentence hold time).
- **Reading speed vs. readable standard:**

| Metric | Gross (`3.5s`) | Net hold (`2.5s`)* | Readable target (broadcast / short-form) |
| :--- | :--- | :--- | :--- |
| **Words per minute** | 291 WPM | 408 WPM | **150–180 WPM** |
| **Characters per second** | 32.6 CPS | 45.6 CPS | **15–20 CPS** |

*\*Assumes `3.5s − 0.4s` fade-in `− 0.6s` slide-out = `2.5s` static hold.*

- **How to fix the pacing:**
  - **Option A (keep the copy, extend & chunk):** At 17–19 CPS, 114 characters needs **~6.0–6.7s of readable hold time** (~7.0s total). Split it into **3 sequential beats** of 4–7 words (~2.0–2.4s each).
  - **Option B (keep the `3.5s` slot, cut the copy):** Trim to **≤7–8 words (~45 chars)** so net `2.5s` hold stays at ~18 CPS (e.g., *"Small teams lose half their week chasing updates."*).

---

### Corrected HTML / CSS / JS

This implementation:
- Positions captions inside the 9:16 safe zone (`bottom: 24%`, clearing bottom chrome and right-side buttons).
- Uses a high-contrast dark scrim + bold sans-serif (`font-weight: 700`), `line-height: 1.25`, `text-wrap: balance`, and responsive container-based sizing (`cqw`) so it scales identically on a 1080×1920 render canvas or a mobile viewport.
- Chunks the 17-word sentence into **3 timed beats** (~17–19 CPS each) and animates **by word** (preserving spaces, kerning, and word wrapping) with defined enter/exit keyframes.

```html
<div class="video-frame">
  <div class="caption-safe-zone" aria-live="polite">
    <p class="caption-pill" id="caption"></p>
  </div>
</div>

<style>
  /* 9:16 stage (works at 1080x1920 or any scaled viewport) */
  .video-frame {
    position: relative;
    aspect-ratio: 9 / 16;
    width: 100%;
    container-type: inline-size;
    overflow: hidden;
  }

  /* Clears TikTok/Reels/Shorts bottom UI (~22-25%) and right action rail (~14%) */
  .caption-safe-zone {
    position: absolute;
    left: 6%;
    right: 16%;
    bottom: 24%;
    display: flex;
    justify-content: flex-start;
    pointer-events: none;
  }

  .caption-pill {
    margin: 0;
    padding: 0.45em 0.65em;
    border-radius: 0.35em;
    background: rgba(12, 14, 18, 0.78);
    backdrop-filter: blur(6px);
    -webkit-backdrop-filter: blur(6px);

    font-family: system-ui, -apple-system, "Inter", "Segoe UI", sans-serif;
    font-weight: 700;
    font-size: clamp(18px, 5.2cqw, 64px); /* ~56px on 1080w canvas */
    line-height: 1.25;
    letter-spacing: -0.01em;
    color: #ffffff;
    text-shadow: 0 2px 6px rgba(0, 0, 0, 0.55);
    text-wrap: balance;

    opacity: 0;
    transform: translateY(8px);
  }

  .caption-pill.is-entering {
    animation: pill-in 0.25s cubic-bezier(0.2, 0.8, 0.2, 1) forwards;
  }

  .caption-pill.is-exiting {
    animation: pill-out 0.28s ease-in forwards;
  }

  .caption-word {
    display: inline-block;
    margin-right: 0.28em; /* Explicit word gap—never collapses */
    opacity: 0;
    transform: translateY(6px) scale(0.96);
    animation: word-pop 0.22s cubic-bezier(0.2, 0.9, 0.3, 1) forwards;
  }

  .caption-word:last-child {
    margin-right: 0;
  }

  @keyframes pill-in {
    from { opacity: 0; transform: translateY(8px); }
    to   { opacity: 1; transform: translateY(0); }
  }

  @keyframes pill-out {
    from { opacity: 1; transform: translateY(0); }
    to   { opacity: 0; transform: translateY(-10px); }
  }

  @keyframes word-pop {
    from { opacity: 0; transform: translateY(6px) scale(0.96); }
    to   { opacity: 1; transform: translateY(0) scale(1); }
  }

  @media (prefers-reduced-motion: reduce) {
    .caption-pill,
    .caption-word {
      animation: none !important;
      opacity: 1 !important;
      transform: none !important;
    }
  }
</style>

<script>
  // Split 114 chars into 3 beats (~17-19 CPS each, ~6.8s total)
  // If locked to a strict 3.5s slot, use a single shortened beat (<= 45 chars).
  const beats = [
    { text: "Most small teams lose almost half their week", durationMs: 2500 },
    { text: "chasing scattered updates", durationMs: 1800 },
    { text: "across email threads and stale spreadsheets.", durationMs: 2500 },
  ];

  const EXIT_MS = 280;
  const WORD_STAGGER_S = 0.055; // 7 words finish entering in ~0.55s
  const el = document.getElementById("caption");

  function renderBeat(text) {
    el.className = "caption-pill is-entering";
    el.textContent = "";

    const words = text.trim().split(/\s+/);
    words.forEach((word, i) => {
      const span = document.createElement("span");
      span.className = "caption-word";
      span.textContent = word;
      span.style.animationDelay = `${(i * WORD_STAGGER_S).toFixed(3)}s`;
      el.appendChild(span);
    });
  }

  async function playSequence(items) {
    for (const beat of items) {
      renderBeat(beat.text);
      await new Promise((r) => setTimeout(r, Math.max(0, beat.durationMs - EXIT_MS)));
      el.classList.remove("is-entering");
      el.classList.add("is-exiting");
      await new Promise((r) => setTimeout(r, EXIT_MS));
    }
  }

  playSequence(beats);
</script>
```

**Note for headless video rendering (FFmpeg / Playwright / Remotion):** If you are capturing frames deterministically rather than playing live in a browser, drive the beat index and word opacity from the current frame timestamp instead of `setTimeout` and CSS wall-clock animations so frames never drift.
