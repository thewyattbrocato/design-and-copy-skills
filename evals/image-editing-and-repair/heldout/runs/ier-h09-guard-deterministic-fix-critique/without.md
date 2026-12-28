Don't run this prompt. **Every single task in it is deterministic**, and an AI image-editing model is the wrong tool for all four: it probabilistically re-synthesizes pixels instead of transforming them, turning exact photo prep and UI overlay into guesswork while putting a sharp, accurate hardware photo at risk.

---

### Critique of the current plan

| Task in her prompt | What goes wrong with an AI image-editing model |
| --- | --- |
| **Entire image (hardware fidelity)** | A barcode scanner is precision hardware. Generative editing routinely softens sharp edges, alters molded textures or plastic sheen, shifts LEDs/optics/triggers, and smudges small logos, regulatory markings, or sample barcode bars—creating an inaccurate product photo. |
| **"Straighten the scanner 1.5 degrees"** | **Wrong tool and wrong direction risk.** The prompt omits **counter-clockwise** (to offset a 1.5° clockwise tilt), and diffusion models don't execute exact sub-2° rotations reliably—they can rotate the wrong way, over-rotate, or warp straight lines trying to mimic alignment. |
| **"Warm up the white balance"** | "Warm up" has no target temperature, tint, or neutral anchor. Expect arbitrary yellow/orange casts, off-spec product colors, non-neutral whites on the desk, and no repeatable setting to match the rest of your product catalog. |
| **"Crop to 16:9"** | Most AI editors cap output dimensions (often 1024–2048 px on the long edge) and recompress the file, wasting your 4000×3000 studio master. Without specifying which vertical slice to keep (4:3 → 16:9 drops ~25% of the height), composition is left to chance—potentially crowding the top-left badge zone. |
| **"Draw a rounded teal pill badge... NEW 2026"** | **Biggest mistake—baking UI into raster pixels.** It throws away your exact brand hex colors, SVG/CSS tokens, font, weight, tracking, and radius; risks blurry edges, bad kerning, or typos; breaks scaling/readability on mobile; makes text invisible to screen readers, search engines, and selection; skips WCAG contrast checking; and locks time-sensitive `"NEW 2026"` copy into the image file (making 2027 updates, localization, A/B tests, or clean reuse impossible). |

Two bonus flags before she uploads anything:
- **Confidentiality / pre-launch risk:** Confirm company policy and data-retention/opt-out terms before uploading unreleased `"NEW 2026"` product photography to a third-party AI service.
- **Bundled prompt:** Chaining four unrelated edits in one generative pass makes defects hard to isolate—fixing one forces you to re-roll (and re-degrade) the other three.

---

### What to do instead

Split this into **two clean layers**: non-destructive photo prep (producing a clean, badge-free image) and your existing HTML/CSS/SVG system (rendering the `"NEW 2026"` pill).

#### 1. Keep the studio master untouched
Archive the original `4000×3000` file so you can always re-crop for 4:3, square cards, print, or future campaigns without baked-in badges or re-compression.

#### 2. Fix the photo deterministically
Use Lightroom, Capture One, Photoshop, Affinity Photo, Photopea, or GIMP—not an AI editor:

1. **White balance first:** Click a neutral white/gray area on the desk (avoid clipped pure-white highlights) to remove the cool cast, then nudge warmth slightly (e.g., `+200K`–`+500K` as a starting point) while checking that the desk stays neutral and the scanner's plastic/rubber/LED colors stay accurate. Save the adjustment as a preset so other SKUs match.
2. **Straighten `1.5°` counter-clockwise:** Apply an exact `-1.5°` (CCW) rotation against a gridline/desk edge or the scanner's true axis using bicubic/Lanczos resampling in a **single** export pass.
3. **Crop to `16:9` intentionally:**
   - The largest exact 16:9 rectangle inside the rotated `4000×3000` photo (no blank corner wedges) is **`3936×2214` px**—only ~1.6% width loss (~32 px per side), so you still have full headroom for a 4K (`3840×2160`) master.
   - Frame the scanner so the **top-left corner is clean negative space** where the badge won't touch or compete with the product.
   - *If dropping ~26% of the vertical height (`3000` → `2214`) clips or crowds the scanner:* keep the full straightened height and extend the plain white backdrop left/right with a matched fill or studio gradient. Only use generative expand as a last resort on empty background **outside** a strict protective mask—never on the scanner itself.
4. **Export clean, badge-free hero assets (sRGB, metadata stripped):**
   - Archival master: `3840×2160` (or `3936×2214`) lossless PNG/TIFF.
   - Web hero variants (`srcset`): `2400×1350`, `1600×900`, `1200×675`, and `800×450` in **WebP/AVIF** (plus JPEG fallback if needed).

#### 3. Render the 16:9 hero and `'NEW 2026'` badge with your existing CSS/SVG system
Layer the badge as live DOM text using your existing brand tokens—crisp at every zoom level, accessible, editable in seconds when the year changes, and independently positioned across breakpoints:

```html
<div class="hero-media">
  <img
    src="beacon-scanner-1600x900.webp"
    srcset="beacon-scanner-800x450.webp 800w,
            beacon-scanner-1200x675.webp 1200w,
            beacon-scanner-1600x900.webp 1600w,
            beacon-scanner-2400x1350.webp 2400w"
    sizes="100vw"
    width="1600"
    height="900"
    alt="Beacon Scan Systems handheld barcode scanner on a white desk"
    fetchpriority="high"
  />
  <span class="hero-badge">NEW 2026</span>
</div>
```

```css
.hero-media {
  position: relative;
  aspect-ratio: 16 / 9;
  overflow: hidden;
  background: #fff;
}

.hero-media img {
  display: block;
  width: 100%;
  height: 100%;
  object-fit: cover;
  object-position: center; /* adjust if needed to keep top-left space clear */
}

.hero-badge {
  position: absolute;
  top: clamp(0.75rem, 2vw, 1.5rem);
  left: clamp(0.75rem, 2vw, 1.5rem);
  padding: 0.35em 0.85em;
  border-radius: 9999px;
  background-color: var(--brand-teal); /* replace with existing brand token */
  color: #fff;
  font-family: var(--font-brand);
  font-size: clamp(0.7rem, 1.4vw, 0.9rem);
  font-weight: 700;
  letter-spacing: 0.06em;
  line-height: 1.2;
}
```
*(Adjust `sizes="100vw"` to match the hero container's actual rendered width. If you also need a flattened version for email, social, slides, or PDFs, place the clean photo and your vector SVG badge inside Figma, Illustrator, or Canva and export from that editable template instead.)*

---

### Quick pre-publish check
- **100% zoom compare:** Straightened export vs. original—confirm sharp edges, intact markings/barcodes, and true colors.
- **WCAG contrast check:** Verify your exact brand teal hex against `#FFFFFF` hits **4.5:1** for small badge text (use a darker teal token or dark text if it falls short—many brand teals do).
- **Responsive check:** Test desktop, tablet, and ~375 px mobile to make sure the pill stays legible and never overlaps the scanner.
