**Verdict:** The bones are solid—late-binding CMYK, dark/light halo checks, sRGB conversion with embedded ICC, and stripping metadata *before* C2PA signing are all the right instincts. **Don't lock it yet, though:** there are **4 genuine breakages** (mainly in sequence order, cutout/alpha handling, archive immutability, and metadata/C2PA) that will cause artifacts, rework, or silent provenance/privacy failures in production.

---

### What's Already Solid (Keep)
- **WebP primary + JPEG fallback**, converted to sRGB with embedded ICC.
- **Late-binding CMYK** (staying in wide-gamut RGB until the printer supplies their ICC profile).
- **Inspecting cutouts on `#111111` and `#F8F8F8`** to catch edge halos and banning baked checkerboards.
- **Stripping metadata before C2PA signing** so signing isn't immediately invalidated.

---

### Fix Before Locking (Actual Breakages)

#### 1. Sequence Order: 3 Real Bugs
- **Don't lock crop/aspect at step 1.** Hard-cropping before creating the archive master destroys framing margin needed for downstream ratios (16:9 hero, 4:5 social, 1:1 PDP, 9:16, print bleed) and contact-shadow room. **Fix:** Remove dead waste or use *non-destructive guides* early; keep uncropped canvas + margin in the master and apply final crops at derivative export.
- **Don't upscale *after* isolating the cutout—and gate generative denoise on hardware.**
  - Running an upscaler on an isolated cutout loses background edge context and commonly strips, corrupts, or desyncs alpha (or bleeds black/white matte pixels back into the edges, undoing your cutout).
  - Even `denoise 0.15` in a diffusion/AI upscaler can warp **Meridian Audio's wordmarks, dial markings, fine speaker grilles/mesh, and brushed-metal grain**.
  - **Fix:** Normalize orientation/exposure/dust first -> **upscale the full RGB plate *only* if native resolution is below your largest required deliverable** (targeting that max size once, in a color-managed path—many AI upscalers expect 8-bit sRGB and shift wide-gamut/16-bit tones if fed blindly) -> *then* isolate the cutout. If you must upscale an already-cut plate, use a non-generative upscaler on RGB (with padded edge bleed) and deterministic resampling on alpha—never generative denoise on the mask. Add a **side-by-side / overlay comparison against the source plate** (not just 100% standalone inspection) on logos, text, controls, and mesh.
- **Don't flatten shadows, light wrap, and grain into your only archive master.**
  - Baking **unified grain** into the master causes muddiness, moiré, and bloated/ringed WebP/JPEG files when downscaled for web—and prevents reusing the clean cutout on new backgrounds.
  - **Fix:** Archive a **layered 16-bit master** (PSB/PSD or layered TIFF—with ZIP compression, which outperforms LZW on 16-bit images) separating: clean neutral-graded cutout, background/plate, scene-match grade adjustment (distinct from your base neutral grade), contact shadow, subtle light wrap (go very light on machined/anodized hardware edges so they don't look milky), and unbaked grain. Generate **grain and output sharpening per deliverable scale** at export.

#### 2. Cutouts: Silent Halo & Bit-Depth Gaps
- **Unspecified bit depth, color space, and `alpha = 0` RGB hygiene:** An 8-bit sRGB RGBA PNG is fine for web delivery, **not** as your archive/print cutout master (it clips wide gamut and bands smooth anodized gradients). Keep the **cutout master at 16-bit with embedded wide-gamut ICC** (16-bit TIFF or 16-bit PNG; confirm downstream tools handle whichever you pick). For all straight-alpha RGBA PNGs, **decontaminate/dilate edge RGB colors into fully transparent (`alpha = 0`) pixels**—dirty/black RGB under `alpha = 0` causes dark halos during downscaling or browser resampling even when 100% inspection looks clean.
- **Blind spot in `#111111` / `#F8F8F8` inspection:** Those catch edge halos, *not* faint background ghosts (`alpha = 1–10`) or pinhole leaks (`alpha = 240–254`) on dark/light product surfaces. **Fix:** Also inspect the **raw alpha matte in grayscale** (or over a bright mid-tone chroma backdrop like `#FF00FF` / 50% gray), plus a quick **50%/25% downscaled preview** for resize fringing.

#### 3. Color & Format: Underspecified Specs That Drift
- **"Wide-gamut RGB" is too vague.** Name the exact space (e.g., **Adobe RGB (1998)**, or **ProPhoto RGB strictly at 16-bit**—never 8-bit) and **require an embedded ICC profile**; untagged wide-gamut files get interpreted as sRGB at the printer and print flat/shifted.
- **Add conversion & encoding parameters:**
  - Specify **rendering intent** (typically Relative Colorimetric + Black Point Compensation) and use **sRGB v2 (`sRGB IEC61966-2.1`)** for web—v4 still trips up older viewers and pipelines.
  - Specify **WebP encoding mode** (lossy quality floor vs. lossless for crisp UI/cutouts; whether alpha is allowed) and watch **JPEG chroma subsampling**—standard `4:2:0` bleeds fine red/orange LEDs, speaker meshes, and small logos; consider **`4:4:4`** (or check visually at 100%).
- **Close the print handoff loop:** Don't just toss tagged RGB over the wall. Once the printer sends their CMYK profile, require **soft-proofing + out-of-gamut review**, neutral-gray/rich-black check (so neutral hardware doesn't pick up a color cast or exceed ink limits), **vector brand logos/text kept K-only/Pantone where possible**, and confirmation of whether they want **PDF/X-4** vs. flattened CMYK TIFF + bleed specs.

#### 4. Metadata & C2PA: Real Leak and Provenance Bugs
- **EXIF-only scrubbing misses major leak paths.** Workstation paths, usernames, edit history, serials, and AI prompts live outside EXIF—in **XMP** (`History`, `DocumentAncestors`, `Software`), **IPTC** (job IDs, location), **MakerNotes**, **Photoshop `8BIM`/IRB blocks**, **PNG text chunks (`tEXt`/`zTXt`/`iTXt`)**, **WebP `RIFF` chunks**, and **embedded EXIF/XMP thumbnails** (a classic leak that can expose uncropped pre-retouch drafts).
  - **Fix:** Switch from a blocklist to a **strict allowlist** (retain ICC, print DPI/`pHYs`, and any intentional copyright/rights field; ensure PNG doesn't carry conflicting `sRGB` and `iCCP` chunks). **Bake EXIF `Orientation` into pixels before stripping** so files don't rotate sideways. Also decide whether an **internal-only** archive keeps non-PII recipe/lighting/lens metadata (or sidecar) while public exports get scrubbed.
- **Four C2PA pitfalls not covered:**
  1. **Upstream manifest wipe:** Scrubbing all metadata before signing destroys any incoming camera/generator C2PA manifest (`APP11`/`caBX`/`JUMBF`). Ingest upstream manifests as a **parent ingredient** before stripping non-provenance metadata.
  2. **AI-upscale disclosure:** Because the pipeline runs a `0.15`-denoise upscale (and compositing), final manifests must record accurate **`c2pa.actions` / IPTC `digitalSourceType`** rather than implying pure untouched capture.
  3. **Trust chain:** Production signing needs a **CA-issued X.509 cert**, **RFC 3161 trusted timestamp** (so signatures survive cert expiry), and **KMS/HSM-managed keys**—self-signed certs trigger untrusted warnings.
  4. **Format & CDN survival:** Verify your exact C2PA tool/verifier supports your **WebP and 16-bit TIFF** variants, re-check that the **ICC profile survived signing**, and note that **most CDNs, CMS auto-optimizers, and social platforms strip both C2PA and ICC** if they re-encode—verify *after* CDN/CMS ingestion, not only on local exports.

---

### Recommended Revised Sequence
1. **Prep & normalize:** Bake EXIF orientation, dust/blemish/lens cleanup, mild exposure/WB normalization, ingest any upstream C2PA manifest as an ingredient.
2. **Conditional fidelity upscale (full plate):** Run *only* if below max deliverable resolution, targeting that size once in a color-managed path; compare against source plate at 100–200% on logos, text, dials, and speaker mesh.
3. **Isolate & verify cutout:** Straight-alpha 16-bit cutout with edge-color decontamination (`alpha = 0` dilated); inspect grayscale matte + `#111111`, `#F8F8F8`, mid-tone chroma, and a downscaled preview.
4. **Neutral grade + layered composite:** Base neutral product grade -> layered composite (separate scene-match grade, subtle light wrap, contact shadow, non-destructive grain, uncropped canvas).
5. **Save archive masters:** Layered 16-bit ZIP-compressed TIFF/PSB (named wide-gamut ICC, e.g., Adobe RGB 1998 or 16-bit ProPhoto) + clean 16-bit cutout master.
6. **Export channel derivatives:** Per-channel crop/bleed, scale-appropriate grain & output sharpening, convert (Relative Colorimetric + BPC) to sRGB v2 for web (WebP + JPEG) or hold tagged wide-gamut RGB -> soft-proof/convert once printer CMYK profile arrives.
7. **Allowlist metadata scrub -> C2PA sign -> verify:** Strip non-allowlisted EXIF/XMP/IPTC/IRB/thumbnails/text chunks (preserving ICC, DPI, rights), apply CA-signed + timestamped C2PA manifest with accurate `c2pa.actions`/`digitalSourceType`, and verify manifest, trust, ICC, and leak absence (including post-CDN if applicable).

If you share which upscaler, file host/CDN, and C2PA signer you're using, I can flag any tool-specific quirks (e.g., PNG/WebP chunk handling or color-space round-tripping).
