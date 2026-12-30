Assumptions: 1080×1920 (9:16) master canvas scaled proportionally for phone DOM previews, cross-platform organic Reels and paid in-feed ads, English sentence captions (max 2 lines, ~18–28 chars/line).

---

### Severity-ranked audit

#### Critical
1. **Unreadable contrast on bright sunlit snow (`color: #FFFDF7`, no backing/stroke/shadow)**
   - `#FFFDF7` has relative luminance ~0.982. Over pure white snow (`#FFFFFF`), contrast is **~1.02:1**; over bright sunlit snow (`#F0F4F8`), **~1.09:1**; even over cool shaded snow (`#D6E2EE`), **~1.29:1** — far below the **4.5:1** minimum (and **7:1** mobile comfort target).
   - **Fix:** Keep `#FFFDF7` intact over a semi-opaque dark backing plate (`rgba(15, 20, 28, 0.82)`), giving **~10.6:1** worst-case contrast even directly over `#FFFFFF` snow (or warm charcoal `rgba(28, 25, 23, 0.82)` for **~9.8:1**).

2. **Safe-zone collisions on bottom, right, and left (`bottom: 12%; right: 24px; left: 24px;`)**
   - **Bottom `12%` (~230 px at 1080×1920):** Buried behind the creator handle, description, hashtags, audio pill, and progress scrubber. Universal conservative clearance is **~30–35% (~576–672 px)** for organic Reels, and **taller (~38–42%, ~730–806 px)** for **paid in-feed ads** that add a CTA button/card below organic chrome.
   - **Right `24px` (~2.2% of 1080 px):** Collides directly with the like, comment, share, save, and profile rail, which needs **~16–20% (~173–195 px)**.
   - **Left `24px` (~2.2% of 1080 px):** Too close to rounded phone corners and edge crop; needs **~10% (~108 px)**.
   - **Mixed units (`%` + `px`):** `24px` scales wildly differently on a 1080×1920 export (2.2%) versus a ~390 px phone preview (6.2%), yet misses safe margins on both. Use `%` insets throughout.

#### Major
3. **Conflicting wrap rules (`white-space: nowrap` + `text-wrap: balance`) & clipping**
   - `white-space: nowrap` disables wrapping entirely, **nullifying `text-wrap: balance`**. Any cue wider than one line overflows across the right-hand button rail and clips off frame.
   - **Fix:** Use `white-space: normal; overflow-wrap: break-word; text-wrap: balance;` so cues wrap cleanly into max 2 balanced lines inside the safe box.

4. **Undersized type, thin weight, serif face, and tight leading (`font: 300 18px/1.1 'Georgia', serif`)**
   - **Size `18px`:** Only **0.94%** of frame height at 1080×1920 — virtually illegible on a phone. Vertical sentence captions should start around **~48–68 px** (`2.5–3.5%` of height; ~72–96 px only if intentionally styled as 1–3 word punchy callouts). Use container-relative sizing (`cqh`) so DOM previews and 1080×1920 exports scale identically.
   - **Weight `300` & `'Georgia', serif`:** Thin hairlines and light weights shimmer and vanish under H.264/HEVC compression and snow glare. Worse, Georgia typically lacks a `300` weight, causing inconsistent OS/renderer fallbacks. Switch to a **bold (`700`, or `600–800`) high x-height sans-serif** with clear `I / l / 1 / 0 / O` shapes.
   - **Line-height `1.1`:** Crowds multi-line text inside a backing plate and slows scanning; raise to **`1.2–1.3` (`1.25`)**.

5. **`prefers-reduced-motion: reduce` does not protect burned-in video**
   - In burned-in MP4 exports, CSS `@media (prefers-reduced-motion: reduce)` has **zero effect** — it only runs on live DOM/HTML overlays. Also, `.reel-caption` defines no `animation` (making `animation: none` a no-op) and ignores `transition`.
   - **Fix:** Keep baked-in MP4 motion restrained and non-flashing (< 3 Hz, no bouncing), and keep the media query scoped to DOM overlays only (resetting both `animation` and `transition`).

#### Minor
6. **Horizontal alignment & single-element box hygiene**
   - Without `text-align: center` and shrink-wrapping, captions default to left-aligned across the whole frame edge. Use `width: fit-content; max-inline-size: 71%; margin-inline: auto;` so short captions wrap tightly in a compact pill centered inside the `11%..82%` safe zone (leaving `~767 px` max width at 1080 px).
   - Missing `box-sizing: border-box` (padding would expand box past safe edges) and `pointer-events: none` (DOM captions would block phone taps/swipes).
   - Note on `text-wrap: balance`: it balances line lengths cleanly inside a block card, though it does not shrink-wrap the outer background plate to the shorter line width (producing symmetrical padding inside a clean pill). Avoid combining `text-wrap: balance` with inline `box-decoration-break: clone` spans across tight word boxes.
   - Top safe edge (~15% / ~288 px at 1080×1920) should be respected if a shot puts the snowshoer's face, hands, or gear low in frame.

---

### Drop-in CSS fix

```css
/* Parent 9:16 stage (needed so cqh scales identically on phone previews and 1080x1920 exports) */
.reel-stage {
  position: relative;
  aspect-ratio: 9 / 16;
  container-type: size;
  overflow: hidden;
}

/* Primary drop-in fix — single element, no HTML changes required */
.reel-caption {
  position: absolute;
  left: 11%;                  /* ~119 px at 1080w — clears rounded phone corners */
  right: 18%;                 /* ~194 px at 1080w — clears right action-icon rail */
  bottom: 35%;                /* ~672 px at 1920h — conservative organic Reels safe floor */
  box-sizing: border-box;
  width: fit-content;         /* hugs short lines; caps at available 71% (~767 px) */
  max-inline-size: 71%;
  margin-inline: auto;        /* centers inside the safe box (slightly left of canvas center) */
  padding: 0.18em 0.42em;     /* ~10px × 23px at 56px type */
  border-radius: 0.14em;      /* ~8px at 56px type */
  background: rgba(15, 20, 28, 0.82); /* ~10.6:1 with #FFFDF7 over #FFFFFF snow */
  /* Optional warmer brand-matched plate (~9.8:1 over #FFFFFF): rgba(28, 25, 23, 0.82) */
  color: #FFFDF7;
  font-family: system-ui, -apple-system, 'Inter', 'Helvetica Neue', Arial, sans-serif;
  font-size: 56px;            /* fallback for legacy 1080x1920 headless renderers without cqh */
  font-size: clamp(16px, 2.9cqh, 128px); /* ~20px on 390x693 DOM, ~56px on 1080x1920, ~111px on 4K */
  font-weight: 700;
  line-height: 1.25;
  text-align: center;
  white-space: normal;
  overflow-wrap: break-word;
  text-wrap: balance;
  pointer-events: none;       /* DOM overlays never block tap-to-pause / swipe */
}

/* Paid in-feed ads: taller bottom clearance for CTA button/card — confirm in ad placement preview */
.reel-caption--ad {
  bottom: 40%;                /* ~768 px at 1920h (2-line box lands at y ≈ 993–1152 px) */
}

/* Fallback if snowshoer's face, hands, or snowshoes occupy the lower safe band */
.reel-caption--top {
  bottom: auto;
  top: 16%;                   /* ~307 px at 1920h — below ~15% header chrome */
}

/* Optional unboxed open-social variant (test closely on solid pure-white snow frames first) */
.reel-caption--open {
  padding: 0;
  background: none;
  -webkit-text-stroke: 0.12em #0F141C;
  paint-order: stroke fill;   /* keeps stroke outside glyph fills so letters stay crisp */
  text-shadow: 0 2px 10px rgba(0, 0, 0, 0.75);
}

/* Protects live DOM/HTML overlays ONLY — has zero effect on burned-in MP4 pixels */
@media (prefers-reduced-motion: reduce) {
  .reel-caption {
    animation: none;
    transition: none;
  }
}
```

### Quick geometry & workflow checks
- **2-line plate footprint at 1080×1920 (`55.7 px` type):** ~159 px tall — sits at **y = 1089–1248 px** (`bottom: 35%`, organic) or **y = 993–1152 px** (`bottom: 40%`, paid ad), right inside the lower-middle safe anchor.
- **No double captions or trapped exports:** Keep one clean textless master MP4 and one canonical `.vtt`/`.srt` file. Use burned-in exports only where feeds strip sidecars (disabling platform auto-captions so they do not stack over yours), keep baked-in motion gentle and non-flashing (< 3 Hz), and serve the `.vtt`/`.srt` sidecar anywhere players support toggleable captions.
- **Short-line centering:** If a cue is narrow enough to clear the right rail even when centered on the full 1080 px canvas, `margin-inline: auto` inside `left: 11%; right: 18%` shifts only ~38 px left — imperceptible on mobile while guaranteeing wide 2-line cues never hit the buttons.
