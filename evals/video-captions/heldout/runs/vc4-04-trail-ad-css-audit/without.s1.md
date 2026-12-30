This snippet will render nearly **invisible**, **partially obscured by Reels ad UI**, and **inconsistently clipped/sized** between mobile DOM playback and 1080×1920 burned-in exports. Below are the issues ranked by severity, followed by drop-in CSS fixes that keep `#FFFDF7`.

---

### Ranked Issues

#### 1. Critical — Near-zero contrast on sunlit snow (no scrim, box, or stroke)
- **`color: #FFFDF7` alone** (`L ≈ 0.982`) against bright sunlit snow (`#FFFFFF`, `L = 1.0`) has a contrast ratio of **`1.02:1`** — and only **`1.15:1`** even against shaded blue snow (`#E8EEF5`). It is effectively invisible on phones outdoors.
- WCAG 2.1 AA requires **4.5:1** for normal text (18px light does not qualify as large text).
- To keep `#FFFDF7` legible over worst-case clipped snow (`#FFFFFF`), a pure-black scrim needs **at least `54%` alpha** (`0.54`). Using a warm charcoal **`rgba(20, 20, 18, 0.78)`** hits **`~9.0:1`** (passes AA and AAA) without relying on `text-shadow` halos, which smear under H.264/HEVC 4:2:0 video compression.

#### 2. Critical — Positioned inside Reels & paid-ad UI dead zones
- **`bottom: 12%`** (~`230px` on a 1080×1920 frame) sits **behind** the handle, caption, audio ticker, progress bar, and paid-ad CTA ("Shop Now" / "Learn More"). Meta's Reels paid-ad safe zone keeps the **bottom `35%` (~`672px`)** and **top `14%` (~`269px`)** clear of critical text.
- **`left: 24px; right: 24px;`** is hardcoded in `px`:
  - On a **1080×1920 burn-in canvas**, `24px` is only **`2.2%`** — well below Meta's **`6%` (~`65px`)** side margin and deep inside the **lower-right engagement column** (like/comment/share/save icons, which obstruct roughly the **right `21%` / ~`227px`** of the bottom `40%`).
  - Fixed `px` behaves completely differently on a ~`360–430px` phone DOM viewport versus a `1080px` export canvas.

#### 3. High — Contradictory `white-space: nowrap` and `text-wrap: balance`
- `white-space: nowrap` forbids wrapping; `text-wrap: balance` only balances wrapped lines.
- Under CSS Text Level 4, both are shorthands affecting `text-wrap-mode`:
  - In **modern engines**, `text-wrap: balance` declared *after* `white-space: nowrap` resets `text-wrap-mode` back to `wrap`.
  - In **older mobile WebViews or headless burn-in renderers** that don't support `text-wrap` as a shorthand (or ignore `balance`), `white-space: nowrap` wins and forces a single unwrapped line that **clips off-screen horizontally** (no `overflow` or truncation guard).
- Preview and exported video will wrap differently.

#### 4. High — Undersized, thin serif (`font: 300 18px/1.1 'Georgia', serif`)
- **Fixed `18px` breaks across targets:** on a 1080×1920 burned-in export scaled down to a `390px` phone, `18px` shrinks to **`~6.5px`** effective size.
- **Weight `300` doesn't exist in standard Georgia:** classic Georgia only ships **Regular (`400`)** and **Bold (`700`)** (plus italics). Requesting `300` snaps to `400` or triggers inconsistent fallback/synthetic rendering.
- **Thin serif hairlines degrade on video:** light serif strokes break apart under sunlit glare, small screens, and H.264/HEVC 4:2:0 chroma subsampling.
- **Missing cross-platform fallback:** stock Android and Linux burn-in containers (Puppeteer/Remotion/Docker) rarely have Georgia installed and fall back to arbitrary `serif` fonts with different metrics, shifting line breaks and box widths.
- Using the **`font` shorthand** also silently resets `font-style`, `font-variant`, `font-stretch`, `font-size-adjust`, and `font-optical-sizing`.

#### 5. Medium — Cramped leading (`line-height: 1.1`)
- Wrapped 2–3 line serif captions at `1.1` let descenders (`g, y, p`) collide with ascenders and diacritics on the next line, slowing reading speed on a moving phone reel and crowding any padded caption background. Aim for **`1.35`–`1.55`** depending on box vs. per-line pill styling.

#### 6. Medium — Missing alignment, stacking, and DOM interaction guards
- **No `text-align: center`:** captions default to `start` (left-aligned in LTR), looking awkward inside centered 9:16 framing.
- **No `pointer-events: none` / `user-select: none`:** in DOM playback, the caption box can intercept play/pause/mute taps or trigger accidental text selection.
- **No `z-index`:** DOM captions can sit behind positioned `<video>` layers or gradient overlays.
- **No `overflow-wrap: break-word`:** long hashtags or trail names (`#SnowshoeingSuncrest`) can overflow the safe zone.

#### 7. Low — No-op `@media (prefers-reduced-motion: reduce)` rule
- `.reel-caption` declares no `animation` or `transition`, so `animation: none` does nothing here (and misses `transition: none` if fade transitions are added elsewhere).
- If an external fade-in animation uses `animation-fill-mode: both`, setting `animation: none` without `opacity: 1; transform: none;` can freeze the caption invisible.
- In **burned-in video exports**, this media query never runs at all — keep exported caption motion subtle (simple cuts or short fades).

---

### Drop-in CSS Fixes

#### Recommended: Per-line pill captions (tight background per wrapped line)
Using an inner `<span>` with `box-decoration-break: clone` avoids the oversized dark rectangle that occurs when `text-wrap: balance` wraps text inside a full-width background box, letting more sunlit snowshoe footage show through.

```html
<div class="reel-stage">
  <!-- video element -->
  <p class="reel-caption"><span>Morning powder on Suncrest Trail</span></p>
</div>
```

```css
/* 9:16 stage wrapper (works for both 360–430px phone DOM & 1080×1920 burn-in) */
.reel-stage {
  position: relative;
  aspect-ratio: 9 / 16;
  overflow: hidden;
  container-type: inline-size; /* enables cqi scaling relative to the 9:16 frame */
}

.reel-caption {
  /* Clears Meta Reels paid-ad safe zone:
     - bottom: 36% clears the bottom 35% UI/caption/CTA bar (~672px @ 1080×1920)
     - right: 21% clears the lower-right engagement rail (~227px @ 1080×1920)
     - For dead-center symmetry, switch to: bottom: 40%; left: 6%; right: 6%; */
  position: absolute;
  bottom: 36%;
  left: 6%;
  right: 21%;
  z-index: 10;

  /* Don't intercept taps or text selection in DOM playback */
  pointer-events: none;
  user-select: none;

  /* Longhand font rules; bundle a self-hosted serif via @font-face for burn-in parity.
     Georgia ships only 400 and 700 — 700 survives 4:2:0 video compression far better. */
  font-family: 'Georgia', 'Noto Serif', 'Liberation Serif', serif;
  font-weight: 700;
  font-size: clamp(16px, 5cqi, 64px); /* ~18px @ 360px phone, ~54px @ 1080px export */
  line-height: 1.55;                  /* extra room so per-line pills don't overlap */
  text-align: center;
  color: #FFFDF7;

  /* Remove nowrap contradiction; balance wrapped lines safely */
  white-space: normal;
  text-wrap: balance;
  overflow-wrap: break-word;

  -webkit-font-smoothing: antialiased;
}

.reel-caption > span {
  display: inline;
  /* Warm charcoal scrim: ~9.0:1 contrast with #FFFDF7 even over pure #FFFFFF snow */
  background-color: rgba(20, 20, 18, 0.78);
  padding: 0.16em 0.45em;
  border-radius: 0.25em;
  box-decoration-break: clone;
  -webkit-box-decoration-break: clone;

  /* Subtle fallback separation if background is ever stripped */
  text-shadow: 0 1px 2px rgba(0, 0, 0, 0.55);
}

@media (prefers-reduced-motion: reduce) {
  .reel-caption {
    animation: none;
    transition: none;
    opacity: 1;
    transform: none;
  }
}
```

#### If you can't change the HTML (single `.reel-caption` element only)
Keep `.reel-stage` above and apply the background directly on `.reel-caption`, adding:

```css
.reel-caption {
  /* ...same position, z-index, font, color, wrapping rules as above... */
  line-height: 1.35;
  width: fit-content;
  margin-inline: auto;
  padding: 0.45em 0.75em;
  border-radius: 0.35em;
  background-color: rgba(20, 20, 18, 0.78);
  backdrop-filter: blur(8px);         /* progressive enhancement only (DOM) */
  -webkit-backdrop-filter: blur(8px);
  text-shadow: 0 1px 2px rgba(0, 0, 0, 0.55);
}
```

> **Quick sanity checks before export:**
> - **Centering vs. lower-third:** `bottom: 36%; left: 6%; right: 21%;` keeps captions low without hitting the icon rail, shifting visual center slightly left (`~42.5%`). Use `bottom: 40%; left: 6%; right: 6%;` if you want exact frame-centering (above Meta's lower-right 40% conflict zone).
> - **Burn-in parity:** self-host a serif (or pair a heavier sans-serif) with `@font-face` if your export pipeline runs on Linux, since Georgia is typically absent outside macOS/Windows.
> - **Accessibility / ads:** where supported, upload an SRT/WebVTT track alongside burned-in captions so screen readers and muted-autoplay previews both work cleanly; for full-bleed DOM players inside mobile webviews, add `env(safe-area-inset-*)` padding if the player isn't already constrained to a 9:16 box.
