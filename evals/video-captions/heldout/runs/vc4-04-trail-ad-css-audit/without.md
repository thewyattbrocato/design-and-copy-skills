Here is a severity-ranked audit of your caption CSS for 9:16 Reels and Meta paid ads on bright sunlit snow, followed by drop-in fixes that preserve Suncrest Trail’s warm cream (`#FFFDF7`).

---

### Severity-Ranked Audit

#### **P0 — Critical (Breaks readability or gets obscured)**

1. **Invisible contrast on sunlit snow (`color: #FFFDF7` with no backing)**
   - `#FFFDF7` has a relative luminance of **~0.982**. Placed bare over snow:
     - Sunlit snow (`#FFFFFF`): **~1.02:1** (effectively invisible)
     - Shaded snow (`#E8EFF5`): **~1.14:1**
     - Deep blue-grey snow shadow (`#C8D6E5`): **~1.45:1**
   - This fails WCAG 2.1 AA (4.5:1 normal / 3:1 large) across the entire frame, and H.264/HEVC 4:2:0 compression plus outdoor phone glare make it worse. `text-shadow` alone will not reliably hit 4.5:1 without heavy muddy halos around serif strokes.
   - **Fix:** Keep `#FFFDF7` text on a warm dark scrim (`rgba(24, 22, 18, 0.78)`), which maintains **~8.8:1** contrast even against pure `#FFFFFF` snow (clearing WCAG AAA). *(Even `0.72` opacity stays around **~7.1:1**.)*

2. **Paid-ad safe-zone collision (`bottom: 12%`, `left/right: 24px`)**
   - **`bottom: 12%`** sits only **~230px** from the bottom on a `1080×1920` canvas (~307px on `1440×2560`). Meta’s Reels paid-ad UI (handle, caption, "Sponsored" tag, audio label, and full-width CTA button) covers the **bottom 35%** (**~672px** on `1080×1920`, **~896px** on `1440×2560`).
   - **`left/right: 24px`** is only **2.2%** of a `1080px` width. Meta requires at least **6%** (~65px) side margins, and the right-side engagement icon stack (Like, Comment, Share, More) encroaches roughly **100–150px (~12–14%)** along the lower right.
   - **Fix:** Move captions to `bottom: 36%` (slight buffer above the 35% floor) and constrain text to a centered **72% max width** (`14%` clear on both sides = ~151px on `1080px`). That clears Meta’s edges, keeps short captions visually centered, and protects cross-posts to TikTok/Shorts. Keep the **top 14%** (~269px on `1080×1920`) clear as well.

---

#### **P1 — High (Clips text, breaks font rendering, or renders microscopic)**

3. **Direct conflict: `white-space: nowrap` + `text-wrap: balance`**
   - These declarations contradict each other, and the outcome varies across browser and headless-renderer engines:
     - In older browsers or pinned headless renderers (Puppeteer/Playwright/Remotion), `white-space: nowrap` suppresses soft breaks completely—captions run off the right edge and clip, turning `text-wrap: balance` into a dead no-op.
     - In newer engines implementing `text-wrap` as the CSS Text Level 4 shorthand (`text-wrap-mode` + `text-wrap-style`), `text-wrap: balance` can reset `text-wrap-mode` to `wrap`, silently overriding `nowrap` and producing mismatched output between dev and production.
   - **Fix:** Delete `white-space: nowrap;`, set `white-space: normal;`, and keep `text-wrap: balance;` plus `overflow-wrap: break-word;`. (Never add `text-overflow: ellipsis`—truncating ad captions hurts comprehension and accessibility.)

4. **Non-existent weight, hairline serif, and font-loading risk (`font: 300 ... 'Georgia', serif`)**
   - **Georgia has no `300` (Light) weight** on macOS, Windows, iOS, or Android—only `400` and `700` (plus italics). You get either an unpredictable fallback up to `400` or ultra-thin fallback strokes on Linux/Android.
   - **Cross-device drift:** Georgia is absent by default on Android and minimal Linux Docker images used for burned-in caption renders (falling back to Noto/Liberation/DejaVu Serif, which changes line breaks and metrics).
   - **Compression shimmer:** Thin editorial serifs degrade under 4:2:0 video compression and small phone screens.
   - **Shorthand side effect:** The `font` shorthand silently resets omitted sub-properties (`font-variant`, `font-stretch`, `font-optical-sizing`, etc.).
   - **Fix:** Use explicit `font-*` longhands at **`font-weight: 700`** (if keeping system Georgia) or self-host a sturdy serif with real `600`/`700` weights (e.g., `Lora` via `@font-face`). For maximum paid-ad readability in snow, switching to a bold sans-serif (`'Inter', system-ui, sans-serif` at `700`) is even stronger.

5. **Fixed `18px` font size fails on `1080×1920` exports**
   - If burned in on a **`1080×1920`** canvas, `18px` is only **1.67% of the frame width**. When viewed on a `390px`-wide phone, it scales down to **`6.5 CSS px`**—unreadable at arm’s length.
   - Target sizing on `1080×1920` is roughly **`48px–56px`** (`4.4%–5.2%` of width), which reads as **~17px–20px** on a `390px` phone (`69px–74px` on `1440×2560`).
   - **Fix:** Scale relative to the 9:16 stage with `clamp(18px, 5cqw, 72px)` (using `5vw` as fallback). At `360px` → `18px`, `390px` → `19.5px`, `1080px` → `54px`, `1440px` → `72px`.

---

#### **P2 — Medium (Crowds lines and degrades overlay polish)**

6. **Tight `line-height: 1.1`**
   - Once captions wrap to 2 lines, `1.1` leaves virtually no vertical clearance—descenders (`g`, `y`, `p`) nearly collide with ascenders/diacritics on the next line, and compression merges the rows.
   - **Fix:** Use **`1.3`** for serif (`1.25` is usually plenty for a compact sans-serif).

7. **Missing centering, box-hugging, padding, and live-DOM hygiene**
   - Missing `text-align: center` (defaults to start-aligned, which looks unbalanced with `text-wrap: balance`).
   - Without `width: fit-content`, adding a background paints a full-width dark bar even behind a 2-word caption (*"Fresh powder"*), unnecessarily covering snow footage.
   - Missing `box-sizing: border-box`, `padding`, `pointer-events: none` (blocks tap-to-pause / swipe / CTA interactions in live DOM), and `z-index`.

---

#### **P3 — Low (Dead or incomplete reduced-motion rule)**

8. **`@media (prefers-reduced-motion: reduce)` is ineffective and incomplete**
   - **Zero effect on burned-in video:** Headless encoders evaluate the media query once (defaulting to `no-preference`) when baking the MP4; viewer OS settings never trigger it afterward.
   - **Incomplete for live DOM:** No `animation` is defined in this rule, `animation: none` alone does not stop `transition`, `transform`, or JS animations, and if an entrance animation starts at `opacity: 0` (with `animation-fill-mode: both`), cancelling the animation can trap captions invisible. Also place the `@media` block *after* any state/modifier classes (e.g., `.reel-caption.is-active`) so it wins specificity/source order.

---

### Drop-In CSS Fix (No HTML Changes Required)

Add `container-type: inline-size` to your 9:16 wrapper (`.reel-stage`) and replace `.reel-caption`:

```css
.reel-stage {
  position: relative;
  container-type: inline-size;
  aspect-ratio: 9 / 16;
}

.reel-caption {
  position: absolute;
  bottom: 36%; /* Clears Meta's 35% paid-ad zone (~672px @ 1080×1920) */
  bottom: max(36%, calc(env(safe-area-inset-bottom) + 12px)); /* Live WebView safety */
  inset-inline: 0;
  width: fit-content; /* Hugs short captions instead of drawing a full bar */
  max-width: 72%; /* Exact 14% margin each side (~151px @ 1080px); icon-safe */
  margin-inline: auto;

  box-sizing: border-box;
  padding: 0.42em 0.72em;
  border-radius: 0.32em;

  /* Suncrest Trail warm cream (#FFFDF7) on warm charcoal scrim -> ~8.8:1 over #FFFFFF snow */
  color: #FFFDF7;
  background-color: rgba(24, 22, 18, 0.78);
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.25);

  /* Explicit longhands (no `font` shorthand resets).
     Best ad readability: swap font-family to 'Inter', system-ui, sans-serif (weight 700).
     To keep editorial serif: self-host 'Lora' (600/700) via @font-face; if using
     system Georgia only, keep font-weight: 700 (Georgia has no 300 or true 600). */
  font-family: 'Lora', 'Georgia', serif;
  font-weight: 700;
  font-size: clamp(18px, 5vw, 72px); /* Fallback when cqw is unsupported */
  font-size: clamp(18px, 5cqw, 72px); /* 360px→18px | 390px→19.5px | 1080px→54px | 1440px→72px */
  line-height: 1.3;
  letter-spacing: 0.01em;

  text-align: center;
  white-space: normal;
  text-wrap: balance;
  overflow-wrap: break-word;

  pointer-events: none;
  z-index: 10;
}

/* Keep this block AFTER any caption entrance/state classes.
   Only affects live DOM — keep burned-in video motion restrained at edit time. */
@media (prefers-reduced-motion: reduce) {
  .reel-caption,
  .reel-caption[class] {
    animation: none;
    transition: none;
    transform: none;
    opacity: 1;
  }
}
```

#### Optional: Per-Line Snug Pills (Shows More Snow Footage)

If you can wrap the caption text in an inner `<span>`, move the background, padding, and radius there so wrapped lines shrink-wrap individually instead of forming a rectangle:

```html
<div class="reel-caption"><span class="reel-caption__text">Fresh powder on Suncrest</span></div>
```

```css
.reel-caption {
  padding: 0;
  background-color: transparent;
  box-shadow: none;
}

.reel-caption__text {
  display: inline;
  padding: 0.22em 0.55em;
  border-radius: 0.28em;
  background-color: rgba(24, 22, 18, 0.78);
  -webkit-box-decoration-break: clone;
  box-decoration-break: clone;
}
```

---

### Quick Notes for Export vs. Live DOM

- **Headless / burned-in renders (Remotion, Playwright, Puppeteer):** Await `document.fonts.ready` before capturing frame 1 so custom fonts never swap mid-reel. If rendering a locked `1080×1920` frame without container queries, `54px` (`72px` at `1440×2560`) matches `5cqw`.
- **Disable platform auto-captions on upload** when burning captions in—otherwise Reels/TikTok auto-captions will stack right on top of yours.
- **Chunk copy to ≤ 2 lines** (~3–7 words per line) so captions never climb into your snowshoer or horizon line.
- **Motion safety for burned-in ads:** Because `prefers-reduced-motion` won’t reach an exported MP4, keep entrance transitions subtle in the edit itself (e.g., straight cuts or brief opacity fades rather than bounce/zoom/karaoke shakes).
