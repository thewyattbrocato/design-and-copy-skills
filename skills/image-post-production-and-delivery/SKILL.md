---
name: image-post-production-and-delivery
description: >-
  Use when taking an approved photograph or generated raster image through final finishing, upscaling, alpha cutout cleanup, color-space normalization, composite cohesion, or metadata-safe export, in any words - "our cutouts show pale edges on dark banners", "upscale before or after grading", "this cutout looks pasted onto the backdrop", "remove GPS while keeping C2PA and ICC profiles", "write a web and print handoff spec". Covers finishing stage order, fidelity versus creative upscaling, RGBA transparency and dual-surface fringe checks, 16-bit masters versus sRGB web and print CMYK handoff, shadow/light-wrap/grain compositing, and selective EXIF removal preserving provenance. Not for initial prompting, generative inpainting, raw artifact diagnosis, legal policy, logos (brand-identity), UI palettes (color-palette), or CSS responsive framing (responsive-layout, layout-structure).
---

# Image post-production and delivery

Approved visuals fail at handoff when teams upscale after grading or compositing, lose tiny label text to generative upscaling, ship cutouts with uncleaned matte fringes or baked checkerboards, deliver untagged 8-bit files, or run blanket metadata strippers that erase ICC profiles and C2PA provenance. Good post-production applies production-grade color, optical, and alpha engineering at working resolution, archives a lossless 16-bit master, and derives every channel export cleanly from that master—without inventing extra work when an existing workflow is already solid or the real problem lives in HTML/CSS.

## Do not produce

- Grading, adding film grain, or compositing onto a small draft and then upscaling the finished composite (which magnifies noise, softens seams, and ruins edge/shadow fidelity).
- Conflating non-generative super-resolution (which has no denoising parameter) with diffusion upscaling, or running unmasked diffusion denoising across tiny printed copy, barcodes, or exact SKU geometry.
- Cutouts shipped with baked-in checkerboard pixels, uncleaned matte fringes, PNG-8 palette quantization, or dirty RGB values in `alpha = 0` pixels that reintroduce halos on downscale.
- Untagged 8-bit exports, premature generic-CMYK conversions before a print shop supplies its press ICC profile, or lossy JPEGs reused as masters.
- Blanket metadata-stripping flags that wipe embedded ICC profiles, C2PA provenance manifests, and IPTC tags—or C2PA manifests signed *before* final pixel resizing and re-encoding.
- Invented blockers or full SOP rewrites when a team's workflow is already technically sound, or raster rework when the request is purely responsive HTML/CSS framing (`aspect-ratio`, `object-fit`, `srcset`) for clean exported files.

## When to use

- Sequencing post-production stages for approved raster images or mixed photo/AI composites.
- Choosing between non-generative super-resolution, masked/hybrid fidelity upscaling, vector overlay, and controlled creative upscaling.
- Auditing and repairing transparent 32-bit RGBA cutouts (matte fringes, straight-alpha decontamination, edge-bleed dilation, translucent glass/plastic, fake checkerboards).
- Committing to a 16-bit master color-management standard, neutralizing synthetic split-tone casts, and specifying sRGB web versus late-binding CMYK print handoffs.
- Executing realistic composite integration (perspective, multi-tier shadows, tone/reflections, light wrap, optical softness, unified grain).
- Writing deterministic multi-channel export specs and selective EXIF/PII cleanup pipelines that preserve ICC profiles and verify post-export C2PA/IPTC provenance.

## When not to use

- Initial image prompting, multi-image series consistency, generative inpainting/object removal, or pixel-defect auditing of raw generations (handle upstream before post-production).
- Formal legal clearance, licensing opinions, or statutory AI disclosure advice (escalate legal questions to counsel; this skill handles operational metadata/provenance survival during export).
- Responsive HTML/CSS image framing, `aspect-ratio`, `object-fit`, `object-position`, or `srcset`/`sizes` on already-clean exports: `responsive-layout` and `layout-structure`, if installed. Answer the frontend question directly and proportionately without dumping raster workflows.
- Vector brand logos, wordmarks, or favicons: `brand-identity`, if installed. UI/brand color systems: `color-palette`, if installed. Written marketing copy claims: `honest-claims`, if installed.
- A short, word-capped operational question needs only the direct answer inside the word limit, with zero preamble.

## When facts are missing

State assumptions in one line (such as assuming 16-bit Adobe RGB master and 8-bit sRGB web delivery as starting points) and never invent extra client deliverables, printer profiles, or payload caps not in the brief. If physical print dimensions at target DPI exceed master pixel dimensions or differ in aspect ratio, flag the exact gap explicitly rather than silently stretching.

## Decisions, in order

Start with Step 0 before loading references or prescribing fixes. Load **only** the reference file(s) matching the active stage—do not dump unrelated checklist sections onto a focused task.

0. **Run the scope and proportionality gate first.**
   - *Wrong layer?* If the assets are already clean and exported and the task is responsive CSS/HTML framing (`aspect-ratio`, `object-fit`, `object-position`, `srcset`/`sizes`), state immediately that no raster post-production pass is needed and give concise, accurate frontend guidance (checking whether the container crops horizontally on X or vertically on Y).
   - *Already sound SOP?* If reviewing an existing post-production SOP that already gets the big engineering pillars right (finish before archiving a lossless 16-bit master, low-risk/fidelity upscaling with 100% check, real alpha checked on light and dark backgrounds, sRGB embedded ICC for web + deferred CMYK for print, selective EXIF removal with post-export C2PA signing/verification), **say clearly in the opening sentence that the SOP is ready to adopt without a rework**. Affirm what already works, do NOT flag reasonable implementation choices (like a low `0.10`–`0.20` denoise ceiling or an early aspect lock when deliverables share one ratio) as mandatory blockers, and limit feedback to **at most 1–3 brief, clearly labeled optional verification checks**.
1. **Lock the finishing sequence and master lineage.** Default: finalize base framing/isolation and reach working/print resolution *before* color grading, compositing, or film grain; archive a lossless 16-bit master (full-frame if multiple aspect ratios derive from it); derive every channel crop, resize, color conversion, and lossy compression in one direction from that master. See [pipeline and upscaling](references/pipeline-and-upscaling.md).
2. **Match upscaler architecture to factual risk and artistic medium.** Default: distinguish **non-generative super-resolution** (ESRGAN/SwinIR/Lanczos—no denoising knob) from **diffusion upscalers** (which have denoising/creativity controls). Protect tiny text, barcodes, and exact SKU geometry with non-generative SR or `0.00`-denoise masking—and make **deterministic vector re-compositing** (warped to curved packaging where needed) the primary standard for print-sharp small copy. For artistic/painterly backdrops with no factual constraints, allow controlled tiled generative upscaling that preserves the original artistic medium (no accidental photoreal drift) and keeps copy-overlay zones calm. Inspect at 100% zoom before grading.
3. **Engineer true 32-bit RGBA cutouts for any surface and scale.** Default: confirm a true 32-bit RGBA alpha channel (color type 6 PNG or lossless WebP-alpha; ban PNG-8/`pngquant` and opaque checkerboards), inspect at 100%+ zoom on a dark surface, a bright/saturated surface, and a solo grayscale alpha view, apply linear-light color decontamination (protecting bright legitimate subject details) plus RGB edge-bleed dilation into `alpha = 0` pixels so downscaling never revives halos, and separate partial-alpha body tint from specular reflections on clear glass/plastic. See [cutouts and alpha](references/cutouts-and-alpha.md).
4. **Commit to one 16-bit master color standard and explicit transforms.** Default: promote 8-bit drafts to **16-bit** before color transforms or grading, commit to **16-bit Adobe RGB (1998)** lossless TIFF for shared print+web masters (`16-bit Display P3` for digital-only), separate neutral normalization from creative look layers, fix synthetic split-tone casts via 3-way balance / RGB curves (not global white balance alone), convert web/social to **8-bit sRGB** (ICC v2, Relative Colorimetric + Black Point Compensation, dithered down to 8-bit), and hold print masters in wide-gamut RGB until the printer's exact CMYK ICC profile arrives for soft-proofing. See [color and masters](references/color-and-masters.md).
5. **Execute physically grounded composite integration.** Default: match perspective/scale and clean trapped inner cutout areas, build a multi-tier shadow stack (`Multiply`, tinted to backdrop shadow hue, preserving underlying surface texture), match black/white point and ambient color bounce (verified with a temporary B&W luminance check), echo blurred environmental reflections on glossy/metallic parts and polished surfaces, integrate edges with depth-of-field softness and subtle blurred-backdrop light wrap, match optical acuity with slight micro-blur if needed, and unify the entire finished frame with one subtle `50% gray` grain layer matched to the backdrop's noise scale. See [composite finishing](references/composite-finishing.md).
6. **Strip sensitive EXIF/PII selectively, preserve ICC/IPTC, and sign C2PA last.** Default: never run blanket strip-all flags on color-managed or provenance-required assets. Selectively remove GPS, device serials, local paths, workstation PII, PNG generation-prompt chunks, and EXIF thumbnails via allow-list or targeted `exiftool` cleanup while retaining ICC profiles and IPTC `digitalSourceType` tags. Because resizing or re-encoding invalidates any upstream C2PA hash, sanitize C2PA ingredient metadata and sign/update the C2PA manifest (`c2patool` or equivalent) as the final post-export step, then verify the actual delivered/CDN file. See [export and metadata hygiene](references/export-and-metadata-hygiene.md).

## Judgment calls

- **Already-sound SOP vs flawed pipeline.** Default: affirm and approve an already-sound SOP up front with at most 1–3 concise optional checks. Change to a worst-first defect critique only when genuine destructive flaws exist (such as upscaling after grain/compositing, overwriting a lossy master, blanket-stripping C2PA/ICC, or shipping haloed cutouts).
- **Non-generative SR + vector overlay vs controlled generative upscaling.** Default: non-generative super-resolution (and deterministic vector overlay for print-sharp small copy) whenever accuracy, SKUs, faces, or typography matter. Change to controlled tiled generative upscaling only for non-factual atmospheric or painterly backdrops.
- **Working color space for the 16-bit master.** Default: commit to `16-bit Adobe RGB (1998)` when both offset print and web/social derive from the same master. Change to `16-bit Display P3` for digital-only brands with no print output.
- **Raster rework vs HTML/CSS framing.** Default: keep already-clean multi-width exports untouched and solve viewport framing with CSS `aspect-ratio`, `object-fit`, `object-position`, and `srcset`/`sizes`. Change to dedicated mobile art-direction crops (`<picture>`) or raster outpainting only when focal-point positioning still clips essential subject matter.

## Output

- Lead with the decisive verdict or corrected sequence, then treat these rules as a technical floor rather than a ceiling: deliver deep, material- and channel-specific engineering execution (exact layer stacks, blend modes, prepress distinctions, concrete tool classes, and verified CLI/preflight checks tailored to the brief's surfaces and lighting) instead of summarizing generic checklist bullets.
- Match response length and scope strictly to the ask: brief and direct for clean-SOP sign-offs, narrow questions, or word-capped prompts; thorough, immediately deployable engineering specs for complex pipeline, cutout, color, compositing, or handoff briefs.
- Use only facts supplied in the brief for handoff specs; never invent extra deliverables or rules.

## Quick checks

- Did you check whether the request is actually HTML/CSS framing or an already-sound SOP before prescribing heavy rework?
- Does upscaling happen before color grading, grain, and compositing, with channel exports derived one-way from a lossless 16-bit master?
- Are non-generative SR and diffusion denoising kept distinct, with small printed copy protected at zero diffusion or overlaid from vectors?
- Do RGBA cutouts pass dark, bright, and alpha-only inspection with linear-light edge decontamination, `alpha = 0` RGB bleed, and true 32-bit encoding?
- Is the color pipeline committed to one 16-bit master space, 3-way split-cast correction, embedded sRGB web conversion (Relative Colorimetric + BPC), and late-binding print CMYK?
- Does metadata cleanup strip GPS/workstation/prompt PII selectively while preserving ICC/IPTC and signing/verifying C2PA after final pixel export?

## References

Load **only** the reference matching the user's specific task:

- [pipeline-and-upscaling.md](references/pipeline-and-upscaling.md): load for finishing stage order, destructive pipeline critiques, upscaler selection (non-generative SR vs masked hybrid vs creative diffusion), and 100% post-upscale audits.
- [cutouts-and-alpha.md](references/cutouts-and-alpha.md): load for 32-bit RGBA alpha verification, matte-halo unmatting/decontamination, `alpha = 0` RGB edge-bleed dilation, translucent glass/plastic masking, and cutout preflight QC.
- [color-and-masters.md](references/color-and-masters.md): load for 16-bit master archival, split-tone synthetic cast neutralization, working color space choice, sRGB rendering intents, and late-binding offset print CMYK handoff.
- [composite-finishing.md](references/composite-finishing.md): load for concrete layer-stack integration of an isolated subject onto a scene (perspective, multi-tier shadows, luminance/tone matching, reflections, light wrap, micro-blur, unified grain).
- [export-and-metadata-hygiene.md](references/export-and-metadata-hygiene.md): load for multi-channel export/print-resolution handoff specs, selective EXIF/GPS/prompt-chunk stripping, ICC/IPTC retention, and post-export C2PA signing/verification.
