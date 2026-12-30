Ranked from most destructive to minor, every issue in the snippet hurts either legibility on sunlit snow or survival inside Instagram/Facebook Reels paid-ad chrome.

---

### Ranked Audit

#### Critical

1. **Unreadable contrast (`#FFFDF7` with no backdrop)**
   - `#FFFDF7` ($L \approx 0.982$) directly on sunlit snow has virtually zero contrast: **~1.02:1** against pure `#FFFFFF` and **~1.16:1** even against shaded blue-white snow (`#E5EDF4`), far below WCAG AA (4.5:1) or AAA (7:1).
   - Over outdoor phone glare and H.264/HEVC video compression, even a soft `text-shadow` alone breaks down on bright snow highlights and sparkles. Keeping `#FFFDF7` requires a dark plate/scrim behind the text (e.g., `rgba(18, 22, 28, 0.78)`, which blends to `#46494E` over pure `#FFFFFF` for **~8.9:1** contrast and up to **~17.9:1** over deep shadows).

2. **Violates 9:16 Reels, paid-ad, and 4:5 crop safe zones (`bottom: 12%; right: 24px; left: 24px;`)**
   - **`bottom: 12%`** (`230px` on a `1080×1920` frame) sits directly under the account handle, ad copy, audio ticker, progress bar, and the paid-ad CTA button. Meta's paid Reels Ads safe zone reserves roughly the **bottom 35%** (`~672px` at `1080×1920`; top ~14%). Worse, a **4:5 feed preview** of a 9:16 ad crops `285px` (**14.8%**) off the top and bottom—cutting off `bottom: 12%` completely.
   - **`right: 24px`** is only **2.2%** of a `1080px` burn-in canvas (vs. **~6.2%** on a `390px` phone DOM)—raw `px` behaves completely differently depending on render target. Either way, it collides with the right-hand action rail (like/comment/share/save icons occupy **~11–14%** on the lower half, roughly `120–150px` at `1080px`). Use container-relative `%` units instead (`left: 6%; right: 14%;`, or symmetric `14%` on both sides to keep text visually dead-center).

#### High

3. **Conflicting `white-space: nowrap` and `text-wrap: balance`**
   - These contradict each other, and browsers diverge on who wins:
     - In **modern engines** implementing the CSS Text Level 4 shorthand, `text-wrap: balance` declared *after* `white-space: nowrap` resets `text-wrap-mode` back to `wrap`, silently undoing `nowrap`.
     - In **older engines/WebViews** that ignore `text-wrap: balance`, `white-space: nowrap` wins and any caption wider than one line clips off the edges (or disappears behind the right icon rail) with no wrapping or fallback.
   - Remove `white-space: nowrap` explicitly and keep captions short (1–2 lines) since browsers cap line-balancing after a handful of lines anyway.

4. **Typography breakdown in `font: 300 18px/1.1 'Georgia', serif;`**
   - **Weight `300`:** Standard Georgia only ships `400` and `700`, so `300` is ignored on systems with Georgia—or worse, maps to an ultra-thin light weight on a fallback serif that evaporates against sunlit snow and gets shredded by 4:2:0 video chroma subsampling. Use **`600`–`700`**.
   - **Size `18px`:** If burned into a `1080×1920` canvas, `18px` scales down to **6.5 CSS px** on a `390px` phone (unreadable). Even in a live `390px` DOM overlay, `18px` is borderline for glanceable outdoor viewing. Scale via container units (`cqi`) so it lands around `~19px` on `390px` DOM and `~52px` on `1080px` burn-in.
   - **Font family `'Georgia', serif`:** Georgia is missing on Android and most minimal Linux containers used for headless Chromium/Playwright/FFmpeg renders, causing fallback fonts with different metrics and unexpected line breaks. High-contrast serif hairlines also shimmer/alias under video compression. Prefer a self-hosted sturdy sans-serif (wait for `document.fonts.ready` before frame capture), or bold `700` if Suncrest Trail's brand mandates a serif.
   - **Line-height `1.1`:** Once captions wrap, descenders collide with ascenders and leave no vertical room for per-line background pills. Use **`1.35`–`1.5`**.

#### Medium

5. **`prefers-reduced-motion: reduce` gaps and burn-in blind spot**
   - **Ineffective for burned-in video:** Viewer OS preferences never reach an offline renderer/MP4 encoder—every viewer sees baked-in motion, so keep burned-in transitions gentle (fade or hard cut, no kinetic bounce).
   - **Incomplete DOM suppression:** `animation: none` does not stop CSS `transition`s or animations on child `<span>` word highlights.
   - **Invisible-caption hazard:** If captions animate *in* from `opacity: 0` or an off-screen `transform` (via `animation-fill-mode`), `animation: none` strands them invisible unless the base state is explicitly `opacity: 1; transform: none;`. (Note: in the isolated snippet, no `animation` is declared yet, so this block is currently inert.)

6. **Missing layout and overlay fundamentals**
   - Without `width: fit-content; margin-inline: auto;` (or an inner `<span>`), applying a dark plate stretches a wide empty bar across the frame for short phrases.
   - Missing `z-index` (risks hiding behind video layers), `pointer-events: none` (blocks tap-to-pause/CTA in live DOM players), `overflow-wrap: break-word` (protects long hashtags/URLs), and `box-sizing: border-box`.
   - `position: absolute` requires a positioned 9:16 parent wrapper (otherwise captions drift to the viewport/page edge).

#### Low

7. **Shorthand resets, mobile safe-area insets, and caption parity**
   - The `font:` shorthand silently resets `font-variant`, `font-stretch`, and `font-weight`; prefer longhand properties.
   - For edge-to-edge mobile webview players, guard `bottom` with `env(safe-area-inset-bottom)` via `max()`.
   - Burned-in captions aren't machine-readable or resizable—avoid pairing them with overlapping platform auto-captions (or provide a `.srt` track if running native captions instead of burn-in).
   - Skip `backdrop-filter: blur(...)` for legibility if rendering frame-by-frame in headless browsers (slow and inconsistently supported in older WebViews); solid translucent alpha is faster and deterministic.

---

### Drop-In CSS Fix (No Markup Changes Required)

Keeps Suncrest Trail's warm cream **`#FFFDF7`**, works across both live phone DOM and `1080×1920` burn-in renders (add `container-type: inline-size` to your 9:16 frame wrapper, or swap the `cqi` line for `font-size: 52px;` if rendering strictly at `1080×1920`).

```css
/* Ensure the 9:16 frame wrapper establishes positioning + container sizing */
.reel-frame {
  position: relative;
  container-type: inline-size;
}

.reel-caption {
  position: absolute;
  /* Clears paid-ad CTA / handle / audio ticker (~35%) and 4:5 crop (14.8%) */
  bottom: max(35%, env(safe-area-inset-bottom));
  /* 6% left edge clearance, 14% right rail clearance.
     Use `inset-inline: 14%` instead if you want strict visual centering. */
  left: 6%;
  right: 14%;
  z-index: 10;

  box-sizing: border-box;
  width: fit-content;
  margin-inline: auto;
  padding: 0.35em 0.65em;
  border-radius: 0.25em;

  /* Keeps #FFFDF7 at ~8.9:1 over pure #FFFFFF sunlit snow */
  background-color: rgba(18, 22, 28, 0.78);
  color: #FFFDF7;

  /* Cross-platform sturdy sans (replace with self-hosted brand font if desired;
     if keeping Georgia for editorial voice, set font-weight: 700). */
  font-family: 'Inter', system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
  font-weight: 600;
  font-size: 20px; /* fallback without cqi */
  font-size: clamp(18px, 4.8cqi, 56px); /* ~18.7px @ 390px, ~51.8px @ 1080px; raise cap for 4K */
  line-height: 1.35;
  letter-spacing: 0.01em;
  text-align: center;

  white-space: normal;
  text-wrap: balance;
  overflow-wrap: break-word;

  /* Safe base state so reduced-motion never strands captions invisible */
  opacity: 1;
  transform: none;
  pointer-events: none;
}

@media (prefers-reduced-motion: reduce) {
  .reel-caption,
  .reel-caption * {
    animation: none;
    transition: none;
    opacity: 1;
    transform: none;
  }
}
```

### Optional Upgrade: Tight Per-Line Pills

Because inline `padding` does not expand line-box height, if you can wrap the caption copy in a `<span>`, moving the background onto it with `box-decoration-break: clone` avoids a chunky rectangle behind uneven lines (use `line-height: 1.5` so stacked line pills don't overlap vertically):

```html
<div class="reel-caption">
  <span class="reel-caption__text">Fresh powder along the ridge at sunrise</span>
</div>
```

```css
.reel-caption {
  padding: 0;
  background-color: transparent;
  line-height: 1.5;
}

.reel-caption__text {
  display: inline;
  padding: 0.14em 0.42em;
  border-radius: 0.2em;
  background-color: rgba(18, 22, 28, 0.78);
  -webkit-box-decoration-break: clone;
  box-decoration-break: clone;
}
```

*(Quick note on contrast math: `#FFFDF7` on `#FFFFFF` is `1.02:1`; blended with `rgba(18, 22, 28, 0.78)` over `#FFFFFF`, the plate becomes `#46494E` giving `8.89:1`, passing WCAG AAA even before factoring in subtle snow shadows.)*
