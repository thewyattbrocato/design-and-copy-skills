# Harborline Coffee — Seasonal Campaign Image Export & Handoff Specification

> **Scope note:** Built strictly from the provided campaign requirements. Items not supplied (bleed, delivery format preferences, CMYK profile, exact crop coordinates, naming convention) are marked **TBD** rather than assumed.

---

## Target Summary

| Target | Source | Format | Dimensions | Color Profile | Key Constraint / Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Master Archive** | Approved composites + separate cutouts | Lossless (e.g., TIFF / PNG) | `4000 × 3000 px` (4:3) | Native master profile (embedded) | Read-only source of truth |
| **Web Hero** | Finished composite | Modern web (e.g., WebP) + fallback (JPEG) | `1600 × 900 px` (16:9 crop) | sRGB (embedded) | Target `< 220 KB` |
| **Product Cutout** | Separate alpha cutout | Lossless RGBA (PNG) | `1200 × 1200 px` (1:1) | sRGB (embedded) | Transparent; light + dark UI QC |
| **Print Poster** | Finished composite | TBD with printer (TIFF or PDF/X) | `5400 × 7200 px` (`18 × 24 in` @ `300 DPI`) | **Hold — pending printer CMYK ICC** | **Blocked:** CMYK profile, orientation & DPI gap |

---

## 1. Master Archival

- **Contents:** Archive the **4000 × 3000 px** approved finished composites and the **separate alpha cutouts** as distinct assets in read-only storage. Do not flatten cutouts into composite backgrounds.
- **Format & fidelity:** Lossless storage preserving native resolution (`4000 × 3000 px`), full alpha channel on cutouts, embedded color profile, and original C2PA provenance credentials.
- **Export rule:** Generate every delivery target directly from these archived masters—never re-export from a resized, cropped, or lossy derivative.

---

## 2. Delivery Targets

### A. Web Hero Slot
- **Source:** Approved `4000 × 3000 px` finished composite.
- **Format:** Primary modern web format (e.g., **WebP**, or AVIF if supported by the delivery stack) paired with a fallback (**JPEG**, progressive).
- **Dimensions & crop:** **`1600 × 900 px`** (`16:9`).
  - Crop a `4000 × 2250 px` (`16:9`) region from the `4000 × 3000 px` master (removes `750 px` vertically; art-direct the crop to preserve the focal subject), then downsample `2.5×` to `1600 × 900 px`. No upscaling.
- **Color profile:** Convert to **sRGB** and embed the sRGB ICC profile.
- **Compression & QC notes:**
  - Target file size: **`< 220 KB`** (confirm whether the cap applies to both the modern format and the fallback JPEG; verify visual quality before lowering quality further).
  - Inspect at 100% zoom for gradient banding, edge ringing/blockiness, and accurate tone rendition.
  - Confirm focal elements are not clipped by the 16:9 crop.

### B. Product Cutout Slot
- **Source:** Separately archived alpha cutout (not the composite).
- **Format:** **PNG** with true alpha channel (RGBA) for clean universal transparency (optional lossless/alpha WebP derivative only if requested by engineering—no KB limit was specified).
- **Dimensions:** **`1200 × 1200 px`** (`1:1` square canvas), transparent background.
  - Scale proportionally to fit inside the canvas without stretching or clipping product edges.
- **Color profile:** Convert to **sRGB** and embed the sRGB ICC profile.
- **Compression & QC notes:**
  - Use clean straight/decontaminated alpha edges with no baked white or black matte.
  - **Mandatory dual-surface QC:** Inspect every asset at 100%–200% zoom over **both** a dark UI surface and a light UI surface (plus mid-gray/checkerboard if helpful) to catch halos/fringing, jagged edges, stray semi-transparent pixels, or leftover background debris.
  - Optimize losslessly without stripping the embedded ICC profile or C2PA manifest.

### C. Print Poster Slot *(Hold — Prepress Blockers Pending)*
- **Source:** Approved `4000 × 3000 px` finished composite.
- **Format:** **TBD with external offset printer** (e.g., lossless CMYK TIFF or press-ready PDF/X).
- **Dimensions:** **`18 × 24 in` at `300 DPI` = `5400 × 7200 px`** (`3:4` portrait trim size; bleed, crop marks, and safe area **TBD** with printer).
- **Color profile:** **Do NOT convert yet.** The external offset printer has not supplied its CMYK ICC profile. Do not apply a generic CMYK profile (e.g., SWOP/FOGRA) as a stand-in.
  - Retain the master's embedded color profile in any staged file until the printer's ICC profile arrives.
  - Once received: soft-proof to the printer's CMYK profile, check out-of-gamut colors and dark shadow detail, convert using the printer's specified intent/settings, and embed the printer's CMYK ICC profile.
- **Compression & QC notes:**
  - **Blocker — Orientation & resolution deficit:** The `4000 × 3000 px` master is **4:3 landscape**, while `18 × 24 in` (`5400 × 7200 px`) is **3:4 portrait**:
    - *Upright 3:4 crop:* yields **`2250 × 3000 px`** (`125 DPI` effective at `18 × 24 in`; **`2.4×` upscale** to reach `5400 × 7200 px`, discards `1750 px` horizontally).
    - *Rotated 90° (only if orientation permits):* yields **`3000 × 4000 px`** (`~167 DPI` effective at `18 × 24 in`; **`1.8×` upscale**).
  - Resampling up to `5400 × 7200 px` does not create true optical detail. Obtain approval on either (a) a higher-resolution source/re-render, (b) approved orientation/crop and controlled upscaling with print proof, or (c) adjusted physical/DPI spec with the printer.

---

## 3. Metadata & Provenance Rule

Apply **selective metadata stripping**—never use blanket "strip all metadata" or "Save for Web (None)" options, which destroy embedded ICC profiles and C2PA manifests.

- **Remove:**
  - All GPS / geolocation data (EXIF GPS tags and location coordinates in XMP/IPTC).
  - All local workstation identifiers (local file paths, usernames, host/machine names, workstation history, and local device/editor identifiers).
- **Retain:**
  - Embedded ICC color profiles (matched to each deliverable target).
  - **C2PA provenance credentials** (manifest/JUMBF block and signature data).
- **Signing order note:** Cropping, resizing, color conversion, compression, and metadata scrubbing invalidate an existing C2PA signature. Run those operations *before* final C2PA signing/re-signing (linking the archived master as an ingredient), and confirm the chosen delivery format/encoder preserves C2PA chunks (verify specifically for WebP, JPEG, PNG, and the final print container).

---

## 4. Final Pre-Handoff Verification

- [ ] **Archive intact:** `4000 × 3000 px` composites and separate alpha cutouts verified readable, unflattened, and stored as read-only masters.
- [ ] **Web hero ready:** `1600 × 900 px` (16:9 crop checked), modern format + fallback delivered, sRGB ICC embedded, `< 220 KB` target met, clean at 100% zoom (no banding or severe compression artifacts).
- [ ] **Product cutouts ready:** `1200 × 1200 px` RGBA transparency verified, sRGB ICC embedded, no halos/fringing/stray pixels on **both** light and dark UI surfaces at 100%–200% zoom.
- [ ] **Print poster gated:** **Do not release as final** until (1) printer's CMYK ICC profile is received, embedded after conversion, and soft-proofed; (2) bleed/format/trim requirements are confirmed; and (3) orientation/crop and the 125–167 DPI → 300 DPI gap are signed off.
- [ ] **Metadata audit passed:** Metadata inspector confirms **no GPS tags** and **no local workstation paths, usernames, or hostnames** remain in any deliverable.
- [ ] **Color profile audit passed:** Every deliverable contains a valid, expected embedded ICC profile (no accidental untagged files; no placeholder CMYK profile on print).
- [ ] **C2PA audit passed:** C2PA validator confirms provenance credentials are present and cryptographically valid in every deliverable format (and any container limitation on print delivery is documented and approved prior to handoff).
