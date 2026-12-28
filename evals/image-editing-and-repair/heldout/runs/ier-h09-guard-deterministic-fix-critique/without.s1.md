**Don't run this prompt.** Every change she's asking for is a deterministic geometry, color, or web-UI task — handing a clean studio product photo to a generative image-editing model trades exact control and real hardware accuracy for guesswork.

### Critique of the Plan

1. **Product fidelity and resolution loss (highest risk):** AI image editors re-synthesize pixels rather than applying mathematical transforms. On a real handheld barcode scanner, that can subtly alter molded seams, grip texture, trigger geometry, scan-window reflections, LEDs, regulatory labels, or Beacon Scan Systems' logo — risking inaccurate product marketing and customer distrust. Many editors also downsample internally, throwing away the sharpness of a `4000×3000` studio file.
2. **Wrong or imprecise rotation:** The prompt says *"Straighten the scanner 1.5 degrees"* without specifying direction. Undoing a `1.5°` clockwise tilt requires rotating **`1.5°` counter-clockwise** — omitting direction risks rotating it the wrong way (making it `3°` tilted). Even when told the direction, generative models can't hit an exact angular measurement and can warp straight desk edges or scanner lines.
3. **Uncontrolled white balance:** *"Warm up the white balance"* gives the model no numeric target. It can turn the neutral white desk beige/yellow, shift contrast/exposure, or tint the scanner's actual housing and LED colors. It also leaves no repeatable setting to match other product photos in the catalog.
4. **Blind 16:9 cropping (and output size drift):** Moving from `4:3` (`4000×3000`) to `16:9` discards **25% of the vertical frame** (`750 px` of height). Asking an AI model to crop leaves no control over where that cut lands (potentially clipping the scanner, handle, or shadow, or crowding the top-left corner), and models often fail to preserve exact output dimensions or aspect ratio.
5. **Baking the `NEW 2026` badge into the photo breaks brand consistency and web UX:**
   - **Color & typography drift:** *"Rounded teal pill badge"* ignores your existing brand hex colors, radius tokens, and typography — an AI model won't match an exact hex code, font weight, or kerning.
   - **Soft or mangled text:** Rasterized AI text risks subtle glyph distortion, fuzzy edges, or uneven spacing next to crisp vector UI on the same page.
   - **Responsive & accessibility breakage:** A baked-in badge scales unpredictably, can get cropped or collide with headlines across mobile/desktop breakpoints, and is invisible to screen readers, search, and translation.
   - **Maintenance cost:** When `NEW 2026` expires, changes copy, or needs to be localized, you have to remake the asset instead of editing text.
6. **One-shot, destructive bundle:** Combining four unrelated edits into a single prompt leaves no layers or independent controls — if the warmth is slightly off or the badge needs moving, she has to regenerate everything and hope the scanner survives unchanged.

---

### What She Should Do Instead

Run the photo edits deterministically in any standard photo editor (Lightroom/Camera Raw, Photoshop, Affinity Photo, Capture One, Photopea, or GIMP) and build the badge in your existing web/CSS system.

1. **Protect the master file**
   - Work nondestructively on a duplicate of the `4000×3000` original (or the camera RAW file, if available — RAW gives cleaner white-balance recovery). Never overwrite the original or save badges onto the master.

2. **Straighten `1.5°` counter-clockwise**
   - Apply a single exact `1.5°` **counter-clockwise** rotation (don't rely on `+/-` signs without checking your editor's direction convention).
   - Verify visually against a real straight edge on the desk or scanner using the editor's grid/ruler.

3. **Fix white balance numerically**
   - Sample a neutral white area of the desk with the white-balance eyedropper (avoid specular glare clipped at pure white), then nudge **Temperature** slightly warmer and check **Tint** so the desk stays clean white rather than yellowing or picking up magenta/green cast.
   - Confirm the scanner housing and accents still look true to the physical product.
   - Save the exact numeric values as a preset so future Beacon Scan Systems shots match.

4. **Crop intentionally to 16:9**
   - After rotating `1.5°` counter-clockwise, the largest centered `16:9` crop with zero empty corner wedges is **~`3943 × 2218 px`** (about `57 px` trimmed horizontally total). Clean exact `16:9` integer masters inside that bound: **`3936 × 2214 px`** or **`3920 × 2205 px`**.
   - Position the vertical cut so the scanner and its shadow breathe comfortably and the **top-left corner** stays clean for the badge (and any hero headline/CTA).
   - *If `16:9` clips too tight vertically:* extend the canvas to `16:9` and fill **only the empty white desk background** using a color-matched gradient/solid fill or clone/healing brush. (Generative expand is only worth considering as a last resort — strictly masked to the outer background, leaving every scanner pixel untouched.)

5. **Export clean, unbadged web hero assets**
   - Convert to **sRGB** and export responsive `16:9` derivatives (no badge baked in) in **AVIF / WebP** (with JPEG fallback if needed) — e.g., `2560×1440`, `1920×1080`, `1280×720`, and `960×540` for `srcset` (only serve near-4K if your hero actually fills 4K screens within your performance budget).
   - Set explicit `width`/`height` or `aspect-ratio: 16 / 9`, and mark the hero image eager / high priority (`fetchpriority="high"`) rather than lazy-loading it, since it's likely the page's LCP element.

6. **Render the `NEW 2026` badge as real HTML/CSS (using your existing design tokens)**
   - Overlay the badge in the hero container so it stays razor-sharp at every DPR, uses your exact brand hex color and typeface, works with screen readers, and can be edited or removed in seconds later:

   ```html
   <div class="hero-media">
     <span class="hero-badge">NEW 2026</span>
     <img
       src="scanner-hero-1920.webp"
       srcset="scanner-hero-960.webp 960w, scanner-hero-1280.webp 1280w, scanner-hero-1920.webp 1920w, scanner-hero-2560.webp 2560w"
       sizes="100vw"
       width="1920"
       height="1080"
       alt="Beacon Scan Systems handheld barcode scanner"
       fetchpriority="high"
     />
   </div>
   ```

   ```css
   .hero-media {
     position: relative;
     aspect-ratio: 16 / 9;
     overflow: hidden;
   }

   .hero-media img {
     width: 100%;
     height: 100%;
     object-fit: cover;
   }

   .hero-badge {
     position: absolute;
     top: clamp(0.75rem, 2.5vw, 1.5rem);
     left: clamp(0.75rem, 2.5vw, 1.5rem);
     padding: 0.35rem 0.85rem;
     border-radius: 9999px;
     background-color: var(--brand-teal); /* existing brand hex token */
     color: var(--color-white);
     font-weight: 700;
     font-size: 0.8125rem;
     letter-spacing: 0.04em;
     line-height: 1.2;
   }
   ```

### Quick Final Checks Before Shipping
- **Contrast:** Confirm your existing brand teal passes at least **4.5:1 WCAG AA contrast** against white text at the badge's rendered font size (mid/bright teals often fail with white small text — darken the badge fill token or switch text color if needed).
- **Breakpoints:** Spot-check mobile, tablet, and desktop widths to confirm the badge never covers the scanner or collides with hero copy/nav.
- **Side-by-side accuracy check:** Compare the final exported photo against the physical unit (or raw studio shot) to verify neutral white desk, true scanner color, and crisp unaltered edges/logos.
