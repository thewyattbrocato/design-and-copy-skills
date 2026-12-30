*Assumptions: general adult English audience, vertical 9:16 (`1080×1920`) Reels burn-in plus mobile DOM preview, standard 1–2 line sentence captions (~18–28 characters/line); if you are authoring 1–3 word punchy beats instead, scale size up as noted below.*

### Severity-Ranked Audit

#### Critical

1. **Unbacked warm cream text on bright sunlit snow (`color: #FFFDF7`)**
   - `#FFFDF7` (relative luminance **0.98**) directly over sunlit snow (`#FFFFFF`, luminance **1.00**) gives **~1.02:1 contrast**—effectively invisible. Even shaded snow (`#DCE6EE`) only reaches **~1.24:1**, far below the **4.5:1** minimum (**7:1+** preferred for mobile video captions).
   - There is no backing plate, outline, or shadow separating the glyphs from moving snow glare.
2. **Bottom clearance (`bottom: 12%`) collides with both organic Reels and paid-ad chrome**
   - At `1080×1920`, `12%` is only **~230 px** from the bottom (`y ≈ 1690 px`).
   - **Organic Reels (cross-post safe baseline):** needs **~30–35%** bottom clearance (**~576–672 px**) to clear the handle, description, hashtags, audio pill, and scrubber.
   - **Paid in-feed Reels ads:** add a CTA button/card that pushes overlaid chrome even higher—start around **~38–42%** (**~730–806 px**) and verify against Meta's live ad preview for the active placement.
3. **Side margins (`left: 24px; right: 24px`) collide with the right icon rail and don't scale**
   - On a `1080×1920` render canvas, `24px` is only **~2.2%** of width. Universal vertical safe zones need **~10% left** (**~108 px**, rounded phone corners/breathing room) and **~16–20% right** (**~173–195 px**, like/comment/share/save rail), leaving a **~768 px** (`x ≈ 120–888 px`) usable width.
   - Even on a `360–390 px` phone DOM overlay, `24px` (~6.2–6.7%) leaves captions clipping under the right-hand action stack.
4. **Fixed `18px` font size is nearly 3× too small on a `1080×1920` burn-in canvas**
   - `18px` happens to approximate readable scale *only* on a `~360–390 px` CSS phone preview (~2.6–2.8% of height). On a `1080×1920` export, `18px` is **0.94% of frame height** (~6 CSS px on a phone—unreadable).
   - Target **~48–68 px** (`2.5–3.5%` of frame height) for sentence captions at `1080×1920`, or **~72–96 px** (`3.75–5%`) for 1–3 word punchy social captions.

#### Major

5. **Conflicting wrap rules (`white-space: nowrap` cancels `text-wrap: balance`)**
   - `white-space: nowrap` forbids line breaks entirely, making `text-wrap: balance` dead code and forcing longer captions straight into the right icon rail or off-screen.
6. **Fragile weight and serif typeface (`300 ... 'Georgia', serif`)**
   - `Georgia` does not ship a true `300` Light weight on most OSes—browsers snap to `400` or synthesize inconsistently between headless burn-in renderers and phones. Thin serif hairlines and lower x-height break up under H.264/HEVC compression and outdoor snow glare.
   - Switch captions to a **high x-height geometric/humanist sans-serif** (distinct `I`, `l`, `1`, `0`/`O`) at **semibold–bold (`600–700`)**. *(If Suncrest Trail uses a serif for brand voice, reserve it for a larger hook title while keeping timed captions in bold sans-serif.)*
7. **Tight leading (`line-height: 1.1`) cramps multi-line captions**
   - Once wrapping is enabled, `1.1` jams ascenders/descenders together on small moving screens (and causes line-hugging boxes to overlap vertically). Use **~1.25–1.35** on a single cue plate (or **~1.42–1.48** if using padded per-line boxes).
8. **Incomplete `prefers-reduced-motion` assumption for burned-in video**
   - `@media (prefers-reduced-motion: reduce)` protects **DOM/HTML overlays only**—it cannot disable animations baked into an exported MP4 for Reels or paid ads. Keep baked-in motion calm, restrained, and non-flashing (**< 3 flashes/sec**) by default.
   - In DOM mode, clearing only `animation: none` misses `transition`, `transform`, and child spans (`*`), and no base `animation` is currently declared on `.reel-caption`.

#### Minor

9. **No top-safe ceiling (`top: ~15%`, ~288 px at `1080×1920`)**—if a tall cue wraps or lifts to avoid a speaker's chin/hands/snowshoes, nothing keeps it out of the status bar and Reels header.
10. **No `text-align: center`**—defaults to left-aligned across the full box width instead of optically centered.
11. **No `pointer-events: none` or `z-index`**—in DOM overlays, captions can intercept taps/swipes (pause, mute, CTA) or fall behind video scrims.
12. **Shorthand `font:` resets all font sub-properties**—longhand properties are cleaner and safer to override per variant.
13. **Missing `box-sizing: border-box` and safe-area insets (`env(safe-area-inset-*)`)**—useful once padding is added and when previewed full-bleed on notched mobile web players. *(Do not add `overflow: hidden` / `text-overflow: ellipsis` or `-webkit-line-clamp` to enforce 2 lines, as silently dropping spoken words breaks accessibility—cap line count in cue authoring.)*

---

### Drop-In CSS Fix (Keeping `#FFFDF7` Warm Cream)

This keeps **Suncrest Trail's `#FFFDF7`** text at **~10.7:1 contrast** even over pure `#FFFFFF` sunlit snow (`rgba(20, 18, 15, 0.82)` warm espresso-charcoal plate), scales identically across **1080×1920 burn-in** and **phone DOM previews** via container query units (`cqh`), and separates **organic** vs. **paid-ad** safe zones.

```html
<!-- Minimal wrapper markup -->
<div class="reel-frame">
  <video ...></video>
  <!-- Add .reel-caption--paid-ad for Meta paid-ad exports; .reel-caption--top-safe if chin/props block lower lane -->
  <div class="reel-caption">
    <p class="reel-caption__plate">Fresh powder on the ridge loop</p>
  </div>
</div>
```

```css
.reel-frame {
  position: relative;
  aspect-ratio: 9 / 16;
  container-type: size; /* lets cqh scale identically at 1080×1920 and 390×693 */
}

/* Default: organic 9:16 Reels safe lane */
.reel-caption {
  --safe-top: 15%;     /* ~288px at 1080×1920: status bar, back button, Reels header */
  --safe-bottom: 33%;  /* ~634px at 1080×1920: handle, caption, audio pill, scrubber (30–35%) */
  --safe-left: 11%;    /* ~119px at 1080×1920: rounded corners & left breathing room */
  --safe-right: 18%;   /* ~194px at 1080×1920: right action icon rail (16–20%) */

  position: absolute;
  inset-block-end: max(var(--safe-bottom), env(safe-area-inset-bottom, 0px));
  inset-inline-start: max(var(--safe-left), env(safe-area-inset-left, 0px));
  inset-inline-end: max(var(--safe-right), env(safe-area-inset-right, 0px));
  max-block-size: calc(100% - var(--safe-top) - var(--safe-bottom));

  box-sizing: border-box;
  display: flex;
  justify-content: center;
  align-items: flex-end;
  pointer-events: none;
  z-index: 10;
}

/* Paid-ad Reels variant: clears the extra CTA button/card above or below organic copy */
.reel-caption--paid-ad {
  --safe-bottom: 40%; /* ~768px at 1080×1920; confirm in live Meta ad preview */
}

/* Optional fallback only when a speaker's chin/mouth or snowshoes occupy the lower lane */
.reel-caption--top-safe {
  inset-block-start: max(var(--safe-top), env(safe-area-inset-top, 0px));
  inset-block-end: auto;
  align-items: flex-start;
}

.reel-caption__plate {
  box-sizing: border-box;
  margin: 0;
  max-inline-size: 100%;
  padding: 0.24em 0.48em;
  border-radius: 0.16em;

  /* Warm dark backing plate: ~10.7:1 contrast with #FFFDF7 over pure #FFFFFF snow */
  background-color: rgba(20, 18, 15, 0.82);
  color: #FFFDF7;

  /* 2.8cqh = ~54px at 1080×1920 (within 48–68px target), ~19.4px on a 390×693 phone DOM.
     If your burn-in engine lacks cqh support, override with fixed 54px at 1080×1920.
     For 1–3 word punchy social captions, raise to 3.75cqh–5cqh (~72–96px at 1080×1920). */
  font-family: 'Inter', 'DM Sans', system-ui, -apple-system, 'Segoe UI', sans-serif;
  font-size: clamp(16px, 2.8cqh, 68px);
  font-weight: 700;
  line-height: 1.3;
  letter-spacing: 0.005em;
  text-align: center;

  white-space: normal;
  text-wrap: balance;
  overflow-wrap: break-word;
}

/* DOM/HTML overlays only — CANNOT disable motion baked into exported MP4 pixels.
   Keep burned-in transitions restrained and non-flashing (< 3 Hz) by default. */
@media (prefers-reduced-motion: reduce) {
  .reel-caption,
  .reel-caption * {
    animation: none !important;
    transition: none !important;
    transform: none !important;
  }
  /* Ensure active cues stay readable instead of stalling mid-fade */
  .reel-caption.is-active,
  .reel-caption.is-active .reel-caption__plate {
    opacity: 1;
  }
}
```

#### Optional Styling Variants (Pick One Only If Desired)

- **Line-hugging translucent boxes** (instead of one shared rectangle): swap `.reel-caption__plate` to `display: inline; box-decoration-break: clone; -webkit-box-decoration-break: clone; padding: 0.12em 0.36em;` inside a block wrapper with `line-height: 1.45` so adjacent line boxes never touch or collide. Do not split individual words into separate inline spans when using `text-wrap: balance`.
- **No-plate heavy outline + shadow** (only if creative forbids a dark rectangle—still less reliable than a plate on pure snow):
  ```css
  .reel-caption__plate {
    background-color: transparent;
    -webkit-text-stroke: 0.12em rgba(20, 18, 15, 0.92); /* ~3.2px visible outer border at 54px */
    paint-order: stroke fill;
    text-shadow:
      0 2px 12px rgba(20, 18, 15, 0.72),
      0 1px 2px rgba(20, 18, 15, 0.9);
  }
  ```

---

### Production & Delivery Checks

- **Single master + sidecar:** Keep a clean textless master MP4 and a canonical `.vtt`/`.srt` file alongside the burned-in Reels/ad exports so web embeds can offer toggleable, accessible closed captions without re-rendering video or showing duplicate text.
- **Line math & grammar:** At `~54px` inside the `~768px` safe width (minus plate padding), expect **~25–26 CPL**—right in the `18–28 CPL` vertical sentence sweet spot. Author cues to **max 2 lines** and insert manual `<br>` breaks at punctuation or clause boundaries when grammatical grouping matters more than visual symmetry.
- **Live placement check:** Scrub bright snow highlights, confirm captions never cover faces/mouths or snowshoe gear, and verify Meta paid-ad CTA clearance in the actual Ads Manager placement preview (button heights vary by phone ratio and app version).
- **Embed fonts for burn-in:** Ensure `'Inter'` or `'DM Sans'` is loaded locally inside your headless renderer so fallback metrics never shift line breaks between preview and export.
