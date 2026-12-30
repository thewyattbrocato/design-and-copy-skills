*Assumptions: conservative universal 1080×1920 (9:16) vertical safe zones for Reels/cross-posts, adult phone viewers, English captions, keeping Suncrest Trail's `#FFFDF7` warm cream text intact.*

## Audit findings (ranked by severity)

### Critical
1. **Near-invisible contrast on sunlit snow (no backing plate, stroke, or shadow).** `#FFFDF7` directly over pure white sunlit snow (`#FFFFFF`) has a WCAG contrast ratio of **~1.02:1**—completely unreadable without a dark backing plate (target **≥ 4.5:1** minimum, **7:1+** comfortable on mobile).
2. **Bottom safe-zone collision (`bottom: 12%`) on both organic and paid ads.** On 1080×1920, `12%` is only **~230 px** up from the bottom—buried behind handles, descriptions, hashtags, audio pills, and scrubbers. Universal conservative bottom clearance is **30–35% (~576–672 px)** for organic posts (only ease toward ~25% after testing a single app's live template), and **paid in-feed ads** stack an extra CTA button/card that needs taller clearance (**~38–42%**, ~730–806 px, verified in the ad platform's preview tool).
3. **Side safe-zone collision and hardcoded pixel offsets (`left: 24px; right: 24px;`).** At 1080 px wide, `24px` is only **2.2%** per side—well inside the **right-hand engagement icon rail (~16–20%, ~173–195 px)** and **left rounded phone corner (~10%, ~108 px)**. Hardcoded pixels also fail to scale consistently between a 1080×1920 burn-in renderer and a ~360–430 px DOM phone overlay.
4. **`white-space: nowrap` cancels `text-wrap: balance` and overflows off-screen.** `nowrap` disables line breaking completely, making `text-wrap: balance` dead CSS while forcing any cue longer than a few words straight through the right icon rail or off the edge of the phone.
5. **Unreadable `18px` font size in burn-in exports (and fixed-unit trap).** On a 1080×1920 canvas, `18px` is only **0.94% of frame height**—scaling down to **~6.5 CSS px** on a 390 px-wide phone. Vertical portrait sentence captions target **~48–68 px** at 1080×1920 (~2.5–3.5% of height; **~72–96 px** for 1–3 word punchy callouts).

### Major
6. **Fragile `300` weight and `'Georgia', serif` face.** Light-weight (`300`) hairline serifs and high stroke contrast erode under MP4 chroma subsampling (`4:2:0`), H.264/HEVC compression, and snow glare on small screens. Use **semibold/bold (`600–700`)** in a plain, high x-height sans-serif with distinct `I`/`l`/`1`/`0`/`O` shapes for timed captions (reserve Georgia for static editorial headlines if used heavily enough).
7. **`prefers-reduced-motion: reduce` does not protect burned-in MP4 pixels.** That media query applies **only to live DOM/HTML overlays**; once captions are rasterized into a Reels or paid-ad MP4, viewers' phone settings cannot turn off baked motion (and headless-browser exporters ignore it). It also omits `transition: none;`. Bake calm, non-flashing motion (**< 3 Hz**—hard cuts or gentle opacity fades, no bouncing/flashing) into the video itself.

### Minor
8. **Cramped `line-height: 1.1`.** Descenders and ascenders crowd on 2-line captions, and adding vertical padding for a backing plate will clip or collide tightly between lines. Use **`1.2–1.3`** inside a single cue box (or `1.45–1.5` if using line-hugging inline boxes).
9. **Missing `text-align: center` and shorthand `font:` reset.** Text defaults to left-aligned inside the container rather than centered in the lower safe band, and the `font:` shorthand silently resets sub-properties (such as `font-variant` and `font-stretch`).
10. **DOM overlay ergonomics (`pointer-events`, `z-index`).** Without `pointer-events: none;` and an explicit `z-index`, live DOM captions can intercept taps on play/pause/CTA controls or render behind video chrome.

---

## Drop-in CSS fix

```css
/* Parent 9:16 stage — use inline-size (not size) so aspect-ratio height never collapses */
.reel-frame {
  position: relative;
  aspect-ratio: 9 / 16;
  container-type: inline-size;
  overflow: hidden;
}

/* Positioning lane: clears left corner (~11% / ~119px), right icon rail (~18% / ~194px),
   and organic bottom chrome (~35% / ~672px) at 1080×1920 -> ~767px safe width */
.reel-caption {
  position: absolute;
  left: 11%;
  right: 18%;
  bottom: 35%;
  z-index: 10;
  margin: 0;
  text-align: center;
  pointer-events: none;
}

/* Modifier: paid in-feed ads (extra CTA button / card below organic chrome) */
.reel-caption--paid-ad {
  bottom: 40%; /* ~768px at 1080×1920; confirm against Meta/TikTok ad preview */
}

/* Modifier: top-safe fallback when snowshoes, hands, or a speaker's chin fill the lower band */
.reel-caption--top {
  top: 15%; /* ~288px at 1080×1920 */
  bottom: auto;
}

/* Cue box: keeps Suncrest Trail's warm cream #FFFDF7 at ~10.5:1 over #FFFFFF snow.
   Single inline-block box avoids translucent double-alpha seams between stacked lines. */
.reel-caption__box {
  display: inline-block;
  max-width: 100%;
  padding: 0.2em 0.46em;
  border-radius: 0.14em;
  background-color: rgba(15, 20, 28, 0.82);
  color: #FFFDF7;

  font-family: 'Inter', 'Helvetica Neue', system-ui, -apple-system, 'Segoe UI', Arial, sans-serif;
  font-size: 20px; /* fallback for legacy DOM browsers without cqw */
  font-size: clamp(18px, 5.3cqw, 64px); /* ~57px at 1080w, ~21px at 390w phone DOM */
  font-weight: 700;
  line-height: 1.25;
  letter-spacing: 0.01em;

  white-space: normal;
  text-wrap: balance;
}

/* DOM/HTML overlays only — cannot disable animations baked into an exported MP4 */
@media (prefers-reduced-motion: reduce) {
  .reel-caption,
  .reel-caption__box {
    animation: none;
    transition: none;
  }
}
```

**Usage markup:**
```html
<div class="reel-frame">
  <!-- video element -->
  <div class="reel-caption reel-caption--paid-ad">
    <span class="reel-caption__box">Fresh powder starts<br>past the ridge loop.</span>
  </div>
</div>
```

### Optional variations
- **Visual horizontal centering:** `left: 11%; right: 18%;` maximizes safe width (~767 px at 1080 px) with a slight left offset to dodge the right button rail. For short 1-line captions that you want strictly centered on the full canvas, switch to `left: 18%; right: 18%;` (~691 px width).
- **Line-hugging tight pills (instead of one rectangular box):** move `background-color`, `padding: 0.12em 0.36em`, and `border-radius` onto a nested `display: inline` span with `box-decoration-break: clone; -webkit-box-decoration-break: clone;` and raise `line-height` to `1.45–1.5` so translucent `rgba` pills do not overlap into darker horizontal seams.
- **Box-free stroke + shadow alternative (less resilient on bright white glare):** only if the creative strictly forbids a backing plate, test `#FFFDF7` with `-webkit-text-stroke: 0.07em #0F141C; paint-order: stroke fill;` plus `text-shadow: 0 2px 10px rgba(0, 0, 0, 0.7);` over peak-snow frames first.
- **Burn-in font reliability:** bundle the sans-serif via local `@font-face` in your MP4 export template so headless rendering never falls back silently to an unintended font.

---

## Quick production guardrails
- **Line breaks & length:** cap vertical sentence cues at **2 lines**, **~18–28 characters per line** (~3–5 words). Insert manual `<br>` breaks at clause/punctuation boundaries so names and tight modifiers stay glued together—don't rely on `text-wrap: balance` alone.
- **Motion & delivery mode:** keep baked-in MP4 motion calm and non-flashing (**< 3 Hz**). Keep a **clean textless master + `.vtt`/`.srt` sidecar** for website/player embeds that support toggleable closed captions, and never stack burned-in text under duplicate platform auto-captions.
- **Ad preview check:** before launching paid spend, preview the export inside Meta Ads Manager / TikTok's ad overlay template—CTA card heights vary by placement and objective.
