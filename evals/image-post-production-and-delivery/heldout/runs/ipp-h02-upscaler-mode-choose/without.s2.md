Treat these two assets with opposite upscaling philosophies: **Asset A needs strict pixel fidelity** (plus a label-integrity safety net), while **Asset B benefits from restrained generative detail synthesis** that protects its painterly brushwork and headline negative space.

| | Asset A: Studio Packshot | Asset B: Greenhouse Backdrop |
|---|---|---|
| **Primary approach** | Faithful / non-generative 4× super-resolution (ideally **masking or vector-swapping the label**) | Controlled creative / tiled diffusion 4× upscale (prefer **2× → 2×** staged pass) |
| **Tool class** | Deterministic SR (e.g., HAT / 4x-UltraSharp / Real-ESRGAN; Topaz Gigapixel *Standard* or *High Fidelity*; Magnific/Freepik *Precision*) | Guided tiled diffusion (e.g., ControlNet Tile / Ultimate SD Upscale, SUPIR, Magnific *Creative* at low settings, Krea at conservative strength) |
| **Denoising / Creativity** | **0 / Off** for pure SR; **≤ 0.10–0.15** only if using a hybrid model *and* text is masked out | **0.20–0.35** denoise; low-to-moderate creativity (**1–3/10**), high resemblance (**7–9/10**) |
| **#1 failure mode** | Hallucinated/garbled 9pt ingredient text, mutated batch code, warped foil logo, plastic frosted glass | Style drift into glossy CGI, tile seams, mist banding, busy noise fighting the headline |
| **Color-grade handoff** | 16-bit TIFF/PNG, lossless, embedded profile | 16-bit TIFF/PNG, lossless, embedded profile |

---

### 1. Asset A — Studio Packshot (4096px)

#### Recommended Approach
- **Use faithful / non-generative super-resolution** for the bottle, dropper, studio backdrop, and reflections. Deterministic SR preserves geometry, frosted-glass stippling, and approved lighting without inventing details.
- **Avoid creative/generative "Recover" or diffusion img2img modes on the label.** They will invent strokes inside 9pt typography, alter INCI spelling, corrupt batch-code digits, and distort metallic foil kerning.
- **Strong recommendation — hybrid/composite workflow for the label:** Upscaling *cannot* recover true letterforms that do not already exist in a 1024px AI-generated master. If the 9pt ingredient copy or batch code is only a few pixels tall at 1024px, even a faithful 4× upscaler will leave letters soft, fused, or borderline illegible at trade-show scale and 100% PDP zoom. The production-safe fix is:
  1. Upscale the bottle plate cleanly to 4096px with a faithful SR model.
  2. **Composite the real vector/high-res label artwork** (exact ingredient copy, batch code, and metallic foil logo) onto the 4096px bottle using surface warp, original grain matching, and specular/reflection blend modes—or mask the label region out of any aggressive enhancement.

#### Denoising / Creativity Guardrails
- **Creativity / Hallucination / Generative strength:** **Off / 0.** Do not enable text-recovery AI modes on regulated ingredient copy (they generate plausible-looking *wrong* characters).
- **If using a hybrid/diffusion-assisted upscaler on the non-text bottle body:** Cap denoising at **`0.05–0.15`** (strictly masked off the label, logo, and batch code), with structure/ControlNet Tile resemblance at **`0.85–1.0`**.
- **Noise reduction (SR sliders):** Keep conservative (low, e.g., **5–20%**) — just enough to suppress 1024px compression/generation mush without smoothing **frosted glass into glossy plastic**.
- **Sharpening:** Keep low (e.g., **0–20%**) to avoid white/dark ringing halos along the bottle silhouette, dark dropper cap, and foil edges.
- **Scaling strategy:** A single native 4× faithful SR pass (e.g., a model trained for 4×) or a **2× → 2×** pass with mild polish on the first step only; A/B the frosted glass grain and label edge before committing.

---

### 2. Asset B — Painterly Greenhouse Backdrop (4096px)

#### Recommended Approach
- **Use controlled creative / tiled diffusion upscaling.** Because there is no text, SKU, or likeness to protect, a purely deterministic upscaler blown up 4× will make foliage look interpolated/mushy and flatten the brushwork at trade-show booth size. A restrained generative pass adds believable brushstroke texture, leaf edges, and micro-detail that survives physical print viewing distance.
- **Prefer a staged `2× → 2×` pass (1024 → 2048 → 4096)** rather than one aggressive 4× leap, using overlapping feathered tiles (e.g., **128–256px overlap**) so seams don't break smooth mist gradients.
- **Protect the headline safe zone:** Apply a soft mask lowering denoise (to **`0.10–0.20`**) across the misty region where the headline will sit so the upscaler doesn't scatter crisp twigs, leaves, or specular dots behind your typography.

#### Denoising / Creativity Guardrails
- **Denoising strength:** Start at **`0.20–0.25`**; only step up to **`0.30–0.35`** if brushwork still feels soft at 4096px (drop slightly lower on the second step of a 2× → 2× pass, e.g., `0.25–0.30` then `0.15–0.20`). Stay under **`0.35–0.40`** — above that, composition and approved mood drift.
- **Creativity / Resemblance / HDR (Magnific-style controls):**
  - Creativity: **Low (`1–3 / 10`)**
  - Resemblance / Structural adherence: **High (`7–9 / 10`)**
  - **HDR / Clarity / Fractality:** **Low (`0–2`)** — high HDR/fractality destroys moody mist, crushes atmospheric depth, and turns soft foliage into noisy, high-contrast micro-detail that competes with the headline.
- **Prompt / Style anchoring (if guided):** Anchor explicitly to *"moody painterly botanical greenhouse, soft dappled sunlight, atmospheric mist, visible soft brushwork."* Avoid photographic keywords (*"photorealistic, 8k photo, DSLR, ultra-sharp, hyper-detailed"*) that shift the approved medium toward glossy synthetic CGI. Add negative constraints against *text, letters, signage, faces, people, sharp micro-noise, HDR crunch, oversharpening*.

---

### 3. Post-Upscale Inspection Checklist (Before Color Grade)

Run this **before** grading: S-curves, saturation, clarity, and LUTs amplify halos, banding, tile seams, and melted text—so grading an unverified upscale creates rework.

#### Shared Baseline (Both Assets)
- [ ] **Exact dimensions & aspect ratio:** True **4096px** on the target dimension, exact 4× aspect lock, no accidental double-scaling or edge cropping.
- [ ] **Lossless working master:** Exported as **16-bit TIFF or PNG** (never 8-bit JPEG) with embedded working color profile (matching your grading pipeline) so misty gradients and frosted glass roll-off don't band during grade.
- [ ] **Master overlay / blink diff:** Layer the approved 1024px image scaled up at 50% opacity (or *Difference* blend) and toggle rapidly to confirm zero global framing shift, warped silhouettes, shifted sunbeams, or unapproved contrast/color drift.
- [ ] **Multi-scale inspection:** Inspect at **100% and 200% zoom** (PDP zoom / close booth view) *and* **fit-to-screen** (macro balance, seams, composition).

#### Asset A Specific Checks
- [ ] **9pt ingredient copy (character-by-character):** Verify every letter, punctuation mark, INCI spelling, baseline, and spacing against the approved packaging file. Watch closely for merged/hallucinated glyphs (`rn`/`m`, `cl`/`d`, `i`/`l`), broken serifs, wavy baselines, or unreadable blur.
- [ ] **Batch code:** Read every character individually (`0`/`O`, `1`/`I`/`l`, `5`/`S`, `6`/`8`/`B`).
- [ ] **Metallic foil logo:** Confirm crisp edge symmetry, consistent stroke weight, exact kerning, and intact foil specular sheen (no dulling, melting, or jagged corners).
- [ ] **Bottle geometry:** Check straight vertical glass walls, shoulder symmetry, cap knurling/threads, bulb shape, and dropper pipette straightness for wobble or warping.
- [ ] **Frosted glass & serum physics:** Confirm fine, natural frosted stipple grain (neither waxy/plastic from over-denoising nor gritty/crunchy from oversharpening), clean specular roll-off, and accurate internal serum tone/meniscus.
- [ ] **Halos & fringing:** Check high-contrast edges (bottle silhouette, cap seam, foil mark, dark ink on frosted label) for white/dark ringing halos, stair-stepping, or magenta/green color fringing.
- [ ] **Cutout & composite seams (if masked/swapped):** View over both pure white and dark backgrounds at 200% for edge matte halos, and confirm swapped label artwork inherits realistic lighting, foil highlight, and subtle grain.

#### Asset B Specific Checks
- [ ] **Tile seams & repetition:** Slowly pan smooth mist and dark shadows at 100% zoom for horizontal/vertical seams, tile-to-tile exposure/tone steps, or echoed leaf/brush stamps.
- [ ] **Style drift:** Compare directly beside the 1024px master to ensure painterly brushwork stayed cohesive—no pockets of glossy CGI, hyper-sharp leaves next to smeared mist, or medium mismatch.
- [ ] **Pareidolia & unwanted hallucinations:** Scan dappled light, glass panes, shadows, and dense foliage for accidental faces, eyes, silhouettes, pseudo-text/signage, distorted botanical anatomy, or stray objects.
- [ ] **Mist integrity & noise uniformity:** Inspect low-contrast mist for contour banding/posterization, magenta/green chroma speckles, or abrupt grain transitions from mist into foliage.
- [ ] **Dynamic range headroom:** Confirm dappled highlights are not clipped flat white (`255,255,255`) and shadows are not crushed flat black (`0,0,0`) with muddy blotches—you need intact highlight/shadow roll-off entering grade.
- [ ] **Depth-plane sharpness hierarchy:** Verify foreground vs. midground vs. distant misty foliage respects the original atmospheric falloff (a common generative artifact is over-sharpening *distant* leaves).
- [ ] **Headline legibility test:** Temporarily drop the actual headline copy (font, weight, color, placement) on top to confirm no newly synthesized twigs, high-contrast dots, or noisy texture compete with the type.

#### Pass / Fail Routing & Print Sanity Check
- **Any failed text/code/logo check on Asset A →** stop and composite the vector label artwork *before* grading (do not ask color grade to salvage raster glyphs).
- **Any tile seam, banding, style drift, or headline clutter on Asset B →** re-run the upscale pass with lower denoise, wider tile overlap, or tighter headline-zone masking *before* grading.
- **Physical booth-size reality check:** At **4096px**, **100 PPI ≈ 41 in wide** (~3.4 ft) and **150 PPI ≈ 27 in wide** (~2.25 ft). That is comfortable for Asset B as an atmospheric booth backdrop viewed from 4–6+ ft, and gives ample retina-zoom headroom for web PDPs—but if Asset A will print larger than ~3 ft with close-up readable 9pt copy, composite the final label as live vector at print dimensions rather than flattening it into the 4096px raster.
