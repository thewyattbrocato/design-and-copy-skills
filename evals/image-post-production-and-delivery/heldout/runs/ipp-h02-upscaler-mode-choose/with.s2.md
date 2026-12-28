Upscale both plates separately from **1024px → 4096px** (`4×`, staged **`2× → 2×`**: `1024 → 2048 → 4096`) **before** promoting to 16-bit for color grading, compositing, or adding film grain—and never conflate **non-generative super-resolution** (no denoising knob) with **diffusion upscaling** (denoising/creativity/structure controls).

*Assumptions:* Both drafts are uncropped base plates (no grain, grade, or composite applied yet). Because exact physical booth dimensions aren't listed, confirm the trade-show vendor's DPI spec before committing to a single 4096px ceiling—at `100–150 DPI` (large-format graphics viewed from several feet away), 4096px covers **27.3–41.0 in** (`4096 / 150` to `4096 / 100`), versus **13.7 in** at `300 DPI` for close-viewed print/collateral.

---

### 1. Upscaling approach by asset

| Asset | Primary architecture | Why & execution path |
| --- | --- | --- |
| **Asset A: Frosted glass serum packshot** *(9pt copy, batch code, metallic foil logo)* | **Non-generative super-resolution** (Lanczos, Real-ESRGAN, SwinIR, or Topaz Standard) + **deterministic vector re-compositing** | High factual/brand-accuracy risk. Run pure non-generative SR in staged `2×` passes (`1024 → 2048 → 4096`) for the bottle, frosted glass, and studio surface. Make **deterministic vector re-compositing** the primary path for print-sharp micro-copy: place the real vector label, 9pt ingredient list, batch code, and foil logo artwork; **cylindrically/perspectively warp** it to match bottle curvature; and blend local studio lighting falloff and metallic specular bounce so it sits in the glass/label surface rather than looking pasted flat. *(If using a hybrid tool on non-label regions, mask the label, copy, batch code, foil logo, and silhouette strictly at **`0.00` diffusion**.)* |
| **Asset B: Painterly botanical greenhouse backdrop** *(no text, no faces, no SKU)* | **Controlled creative / tiled diffusion upscaler** (tiled diffusion / SUPIR / Magnific-class) with **Tile ControlNet / structural resemblance lock** | Low factual risk, artistic medium. First generate a pure **non-generative `4×` base**, then run staged `2× → 2×` tiled diffusion passes on top using soft masks (**faithful-base blending**). Keeping the pure non-generative base underneath lets you paint back over-detailed areas cleanly—especially behind the planned headline—and rescue any spot where brushstrokes or mist go off-model. |

---

### 2. Denoising / creativity guardrails

- **Asset A — Non-generative SR (no diffusion denoise):**
  - Keep it explicit in handoff notes that non-generative SR **has no diffusion denoising or creativity slider**. Do not conflate standard noise reduction/sharpening with diffusion denoising.
  - Keep **noise reduction and sharpening gentle and separate** from any diffusion pass so subtle **frosted-glass gradients**, soft studio highlights, and cap/glass transitions do not band, smudge, or turn waxy/plastic.
  - If using a **masked hybrid** workflow, hold the label, 9pt ingredients, batch code, foil logo, and bottle edges at **`0.00` diffusion**.
  - **Hard prohibition:** Never run an unmasked diffusion pass—and never **`≥ 0.45`** denoising/creativity—across Asset A or across a finished composite containing the bottle. It will mutate characters/digits, skew bottle and dropper symmetry, distort foil lettering, and drift brand colors.

- **Asset B — Tiled diffusion upscaler:**
  - Start at **moderate denoising/creativity: `0.25`–`0.40`** (staying below `≥ 0.45`), locked with **Tile ControlNet / strong structural resemblance** and **sufficient tile overlap** so seams never appear across broad mist, dappled light, or foliage.
  - **Taper denoising lower on the second `2×` pass** (`2048 → 4096`) than on the first (`1024 → 2048`) to refine crispness without hallucinating extra micro-detail.
  - **Preserve the painterly medium:** Explicitly prevent **photoreal drift** (e.g., painted brushstrokes morphing into photographic leaf veins, sharp droplets, or hyper-real glasshouse panes).
  - **Protect soft atmospheric zones:** Shield mist gradients and dappled sunlight from over-sharpening and harsh micro-contrast.
  - **Keep copy zones calm:** Mask/dial back newly generated detail in the planned headline zone via faithful-base blending so foliage and sun-dapple stay quiet behind type.

---

### 3. Mandatory 100% zoom inspection (right after upscaling, before color grade)

Review both 4096px outputs at **true 100% pixel zoom**, toggled side-by-side against the approved 1024px drafts, **before** promoting to 16-bit working space and running neutral normalization or grading:

1. **Typography, batch code, and foil logo (Asset A):** Verify every character, digit, serif, foil-edge contour, and baseline stayed sharp and exact against source copy. Flag any softened, smudged, or mutated 9pt ingredient character or batch digit immediately for deterministic vector replacement rather than trying to fix it during grading/sharpening.
2. **High-contrast silhouettes & smooth gradients (Assets A & B):** Inspect the bottle/dropper glass edges, label borders, foil stamp perimeter, and greenhouse ironwork/leaf cutouts for **ringing halos, double outlines, or stair-stepped diagonals**. Inspect **frosted glass** (Asset A) and **mist/dappled light** (Asset B) for **banding, posterization, or blotchy noise-reduction artifacts**.
3. **Medium, texture, and seam integrity (Assets A & B):** Confirm satin frosted glass and studio surfaces did not turn waxy/plastic (Asset A). For Asset B, verify **painterly brushwork matches the approved draft** (no photoreal drift) and scan smooth shadows and mist regions specifically for **tile-pass grid seams** or repeated edge halos.
4. **Live headline legibility check (Asset B):** Drop **live placeholder headline text** (at approximate final booth/PDP scale, weight, and contrast) over the upscaled backdrop to confirm new upscaler micro-detail did not introduce visual clutter or bright distracting hotspots behind copy. Paint back toward the pure non-generative base mask anywhere text fights the foliage.
5. **Print DPI & aspect-ratio check (Assets A & B):** Verify 4096px satisfies the vendor's booth DPI (`100–150 DPI` at actual viewing distance) and PDP crop needs without stretching. If the required booth graphic width exceeds 4096px at the vendor's mandated DPI, flag the gap explicitly before locking the base plates for color grading.

Once both plates clear this 100% audit, promote them to **16-bit** working resolution for neutral color balancing, grading, compositing, one unified grain pass, and lossless 16-bit master archival.
