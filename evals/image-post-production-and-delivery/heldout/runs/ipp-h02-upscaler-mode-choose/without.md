### Quick Side-by-Side Recommendation

| Dimension | Asset A — Frosted Glass Serum Packshot | Asset B — Painterly Greenhouse Backdrop |
| :--- | :--- | :--- |
| **Core Approach** | **Deterministic / faithful super-resolution** (non-generative) **+ vector label recomposite** if 9pt copy/batch code shows any softness at 1024px | **Controlled generative (tiled diffusion) upscale** blended back against a faithful 4× base |
| **Tool Class (Examples)** | Fidelity/text-preserving SR: Topaz Gigapixel/Photo AI (*Standard* / *Low Res* / *Text & Shapes*), Real-ESRGAN `x4plus`, SwinIR/HAT | Structure-locked tiled upscaler: ControlNet Tile (SDXL/Flux), Magnific/Krea (*Low Creativity*), Topaz *Recovery*/*Redefine* (restrained), or Firefly Creative Upscale |
| **Creativity / Hallucination** | **0 (off / strictly locked)** | **Low-to-moderate** (Magnific `1–2` / ~`15–30%`; resemblance high ~`75–90%`) |
| **Denoising Strength (Diffusion)** | **Not recommended** (if forced: `≤ 0.10–0.15`, ideally `0.00`) | **`0.20–0.35`** (hard ceiling `≤ 0.40`) |
| **Noise Reduction** | **Very low (`0–15%`)** — preserve satin glass frost micro-grain | **Low / selective (`10–25%`)** — preserve organic grain to prevent mist banding |
| **Sharpening / Micro-Contrast** | **Low-to-moderate (`10–25%`), edge-aware only** — avoid halos | **Low (`0–15%`)**, **HDR/Clarity near `0`** — don't crunch moody mist |
| **Primary Failure Mode** | Altered/garbled 9pt INCI text, wrong batch code, warped foil logo, waxy frosted glass | Over-detailed/photorealistic drift, clutter behind headline, tile seams, blotchy mist |

> **Before either upscale runs:** Save both 4096px outputs as **lossless 16-bit TIFF or PNG** in the source RGB working space (do **not** save intermediate JPEGs and do **not** convert to CMYK yet). Also check **effective print PPI** for the booth: at 4096px, you get **~13.6" at 300 PPI**, **~27.3" at 150 PPI** (typical close booth panel), or **~41" at 100 PPI** (wall distance). If Asset B spans a full 8–10 ft wall, confirm whether viewing distance tolerates ~35–45 PPI or whether a secondary print pass (e.g., 8192px) is needed—and always keep the booth/PDP headline as **live vector type**, never baked into Asset B.

---

### 1. Asset A — Studio Packshot (Bottle, 9pt Copy, Batch Code, Metallic Foil Logo)

#### Recommended Approach
- **Primary: Faithful, non-generative 4× upscaling** (one native 4× pass rather than stacked passes that compound ringing; compare against a 2× → 2× test only on the label crop). Do **not** run creative/diffusion upscalers over packaging labels—they predict plausible-looking *letter shapes*, turning real ingredient names, batch digits, and logo serifs into subtle hallucinations (brand + cosmetic-labeling/regulatory risk).
- **Gold-standard production safeguard (recommended for both booth + PDP):** At 1024px total image height, 9pt label copy often occupies only ~4–8 pixels of cap height—meaning **no upscaler can faithfully invent missing characters**. Check the 1024px source first:
  1. Upscale the **bottle, frosted glass, dropper, shadows, and studio backdrop** faithfully to 4096px.
  2. **Re-composite the official vector label artwork** (approved logo, real 9pt INCI ingredient copy, verified batch code) as a Smart Object with perspective warp, matching paper/frosted blend mode, a masked specular layer for metallic foil, and matching micro-grain/focus falloff.
  3. Keep the faithful single-pass upscale only if every 9pt character and batch digit is genuinely sharp and accurate in the 1024px original and stays accurate after upscaling.

#### Denoising & Creativity Guardrails
- **Creativity / Hallucination / Detail Synthesis:** **Off (`0`)**. Zero prompt-driven re-synthesis, zero "AI Enhance," zero relighting.
- **Diffusion Denoise (if a tile tool is ever used):** **`≤ 0.10–0.15`** (prefer non-diffusion `0.00`).
- **Noise Reduction:** **Minimal (`0–15%`)**. Aggressive denoising turns satin frosted glass into flat waxy plastic and erodes thin strokes on 9pt copy and foil edges.
- **Fix Compression / De-JPEG:** Minimal or off unless the 1024px master actually shows JPEG blocking; over-use flattens glass roll-off.
- **Sharpening / De-blur:** **Low-to-moderate (`10–25%`)**, edge-aware only. Skip heavy global unsharp mask before grading—halos around dark ink and glass rims show up clearly on PDP zoom and booth prints.
- **Geometry & Specular Lock:** Lock aspect ratio, straight vertical bottle walls, dropper pipette straightness, and exact foil specular pattern. Keep **face recovery / generative fill OFF**.
- **Tiling (if unavoidable):** Large overlap (`128–256px`) with zero creativity so seams cannot cross the label or glass edge.

---

### 2. Asset B — Moody, Painterly Botanical Greenhouse Backdrop

#### Recommended Approach
- **Primary: Controlled, structure-locked generative (tiled diffusion) 4× upscale** *layered over a faithful 4× base*. Because Asset B has no text, faces, logos, or SKU, light generative synthesis adds believable painterly brushwork, leaf separation, and patina that look far better than mushy deterministic interpolation on a trade-show panel.
- **Headline-safe masking step (critical):** After running the controlled creative upscale, stack it above a clean **faithful 4× base upscale** and paint a soft mask:
  - **60–100% creative pass** on peripheral foliage and foreground architectural details where organic crispness helps.
  - **0–30% creative pass** (mostly smooth faithful base) inside the **mist, dappled-light falloff, and headline safe zone** so busy AI micro-leaves or high-contrast speckles don't fight the headline.

#### Denoising & Creativity Guardrails
- **Diffusion Denoise Strength:** **`0.20–0.35`** (do **not** exceed `0.40`). Higher values redraw approved sunlight beams, shift plant species, or invent distracting branches behind the headline.
- **Structure / Control Lock:** Pair with **ControlNet Tile** (weight ~`0.85–1.0`, end step ~`0.8–1.0`) or equivalent structural lock to hold approved composition, greenhouse glass mullions, and open mist negative space.
- **Creativity / Resemblance Sliders (e.g., Magnific / Krea / Topaz):**
  - Creativity: **Low-to-moderate** (e.g., `1–2` / ~`15–30%`).
  - Resemblance / Fidelity: **High** (e.g., ~`75–90%` / `+1` to `+3`).
  - Fractality / Micro-detail / HDR / Clarity: **Low (`0–15%`)** so moody mist stays soft and shadows don't lift muddy gray or crunch into harsh HDR.
- **Prompt & Negative Guardrails:** Prompt only what is already approved (e.g., *"painterly botanical greenhouse interior, soft dappled sunlight, atmospheric mist, muted lush foliage, soft brushwork"*). Do **not** prompt new hero objects or switch medium toward "photorealistic/hyper-detailed." Explicitly exclude *text, signatures, watermarks, faces, people, bottles/jars, neon saturation, sharp HDR clutter*.
- **Noise Reduction:** **Light (`10–25%`)**. Retain gentle canvas/film grain in the mist—it acts as natural dithering to prevent posterization/banding in large-format print.
- **Tile Blending:** Large overlap (`128–256px`) with feathered seam blending, especially across open haze and straight greenhouse frames.

---

### 3. Pre-Color-Grade Inspection Checklist (Hard Gate)

Inspect **before** color grading—grading amplifies banding, tile seams, color casts, sharpening halos, and garbled typography.

#### A. Shared Checks (Both Assets)
- [ ] **Dimensions & Aspect Ratio:** Exact `4096px` target axis; zero unintended crop, stretch, or shift; verified against final booth panel inches/PPI and PDP zoom crop.
- [ ] **Bit Depth & Color Profile:** **16-bit lossless TIFF/PNG**, working RGB profile preserved (no premature 8-bit JPEG compression or CMYK conversion).
- [ ] **A/B Blink Comparison vs. Approved 1024px:** Overlay 4096px over a bilinear-scaled 1024px original and toggle/difference-blend to catch exposure drift, framing shifts, or green/magenta color casts (common with diffusion upscalers).
- [ ] **Histogram, Clipping & Banding:** Confirm no crushed shadow blacks, clipped specular whites, or stair-step banding in smooth tonal gradients at **100% and 200% zoom**.
- [ ] **Edge Halos & Uneven Noise Floor:** Scan high-contrast edges for bright/dark ringing, chromatic fringing, or "plastic smoothed" patches sitting next to crunchy noisy texture.
- [ ] **Tile Seam Sweep:** Pan horizontally and vertically in tile-sized increments checking straight lines and open gradients for faint grid edges, brightness jumps, or sudden sharpness boundaries.

#### B. Asset A Hard Gates (Inspect at 100%–200% Zoom)
- [ ] **Character-by-Character Copy Audit:** Proof every letter, space, unit (`mL`/`fl oz`), punctuation mark, and INCI spelling in the 9pt ingredient block against the approved regulatory artwork. Zero tolerance for look-alike swaps (`l`/`1`, `O`/`0`, `rn`/`m`, `c`/`e`), merged glyphs, or melted kerning.
- [ ] **Batch Code Verification:** Confirm every digit and character of the small batch code matches the master code cleanly.
- [ ] **Metallic Foil Logo Accuracy:** Overlay against the official Solis Botanics vector mark—check stroke weights, serifs, kerning, foil edge crispness, and ensure no invented rainbow sparkles or melted highlights.
- [ ] **Packaging Geometry:** Confirm straight vertical bottle walls, symmetrical shoulders/cap ribbing, straight dropper pipette, and crisp label corners.
- [ ] **Frosted Glass Fidelity:** Verify satin frost micro-texture stays uniform (not waxy, not salt-and-pepper noisy) with smooth shadow roll-off and clean specular transitions.
- [ ] **Cutout & Background Cleanliness:** Check bottle rim and dropper silhouette for stray dust specks, double-edge halos, or background color spill that would break PDP transparent cutouts.
- *Fail rule:* If even one 9pt letter or batch-code digit is smeared or uncertain, stop before grading and composite the vector label onto the clean 4× bottle plate.

#### C. Asset B Hard Gates (Check Both 100% Close-Up & Fit-to-Screen)
- [ ] **Headline Safe-Zone Test:** Place the **real headline** (live placeholder layer in final font/weight/color/position) over the backdrop now. Confirm no newly hallucinated twigs, bright specular dots, or dark high-contrast blobs broke local readability.
- [ ] **Painterly Medium Consistency:** Confirm brushwork/style still matches the approved 1024px look everywhere—not half-painterly in mist and weirdly photorealistic on foreground leaves.
- [ ] **Hallucination / Pareidolia Sweep:** Scan foliage, arches, and mist at 100% for accidental faces, fake signatures/text/watermarks, stray bottles, impossible fused stems, or repeated cloned leaf clusters.
- [ ] **Mist & Sunbeam Continuity:** Check light shafts and haze gradients for blotchy magenta/cyan/yellow patches, banding, or abrupt focus jumps between background mist and nearby foliage.
- [ ] **Greenhouse Architecture Straightness:** Trace every glass pane mullion, beam, and arch edge for wavy distortion, double lines, or tile offsets.
- *Fail rule:* If any seam, style drift, or busy detail inside the headline zone appears, adjust the mask back toward the faithful 4× base (or re-run at lower denoise) **before** moving to color grade and final CMYK soft-proofing.
