# Harborline Coffee — Seasonal Campaign Image Export & Handoff Spec

> **Release status:** Web hero and product cutout targets can proceed to export. The **print poster target is on HOLD** pending the external offset printer's CMYK profile and resolution/orientation confirmation.

---

## 1. Master Archival

Archive masters as immutable, read-only sources before generating any derivative exports:

- **Finished composites:** `4000×3000 px` (`4:3` landscape), approved versions only.
- **Alpha cutouts:** Archived separately from the flattened finished composites; do not overwrite or flatten into composites.
- **Preservation rule:** Retain native master format, bit depth, embedded color profiles, and C2PA provenance credentials. Do **not** alter masters to meet delivery metadata or compression limits—apply stripping and resizing strictly to derivative exports.
- **Versioning rule:** Regenerate every delivery asset directly from the archived masters (never re-export from compressed web deliverables).

---

## 2. Delivery Target Summary

| Target | Source | Output Dimensions | Format *(recommended)* | Color Profile | Size / DPI Target | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Web Hero** | Finished composite (`4000×3000 px`) | `1600×900 px` (`16:9` crop) | **WebP** *(or AVIF)* primary + **JPEG** fallback | Embedded **sRGB** | `< 220 KB` (`< 220,000 B`) | Ready |
| **Product Cutout** | Separate alpha cutout | `1200×1200 px` (`1:1` square, transparent) | **PNG** (RGBA, 8-bit straight alpha) | Embedded **sRGB** | Transparent; lossless | Ready |
| **Print Poster** | Finished composite (`4000×3000 px`) | `18×24 in` @ `300 DPI` (`5400×7200 px`) | **TBD** with printer *(lossless TIFF or PDF)* | **HOLD** — printer CMYK profile pending | `300 DPI` *(native PPI gap below)* | **HOLD** |

---

## 3. Target Specifications

### 3.1 Web Hero
- **Dimensions & Crop:** `1600×900 px` (`16:9`). From the `4000×3000 px` (`4:3`) master, crop to `4000×2250 px` (removing `750 px` vertically, centered or art-directed to preserve the focal subject), then downsample `2.5×` to `1600×900 px`.
- **Format:** Modern web format (**WebP** primary; **AVIF** optional if supported by the delivery pipeline and C2PA toolchain) plus a **JPEG** fallback (paired via standard responsive markup).
- **Color Profile:** Convert to **sRGB** with the ICC profile embedded.
- **Compression & QC Notes:**
  - Tune lossy quality to stay strictly under **220 KB** (`< 220,000 bytes`, satisfying both decimal KB and binary KiB limits) for the primary asset and target the same cap for the fallback if practical.
  - Check for banding in smooth gradients, edge ringing/halos, and loss of fine detail at `100%` zoom.
  - Verify the `750 px` vertical crop does not clip key subject elements or edges.
  - Use **selective** metadata removal only—do not use blanket "strip all" or "Save for Web" presets that drop the ICC profile or C2PA manifest.

### 3.2 Product Cutout
- **Source:** Use the separately archived **alpha cutouts** (verify native pixel dimensions suffice to populate `1200×1200 px` cleanly without unintended upscaling).
- **Dimensions:** `1200×1200 px` square canvas with transparent background. Scale proportionally (do not stretch) and center with consistent transparent clearance so product edges are not clipped.
- **Format:** **PNG (RGBA, 8-bit straight/unpremultiplied alpha)**. *(If the web pipeline requires smaller payloads, an optional lossless WebP-with-alpha variant may be derived from the same master cutout, subject to C2PA retention checks.)*
- **Color Profile:** Convert to **sRGB** with the ICC profile embedded.
- **Compression & QC Notes:**
  - Use **lossless** compression only; if applying a PNG optimizer, verify it preserves both the ICC profile and C2PA manifest.
  - Use straight (unpremultiplied) alpha—no matte color baked into edge pixels.
  - Inspect edges, fine details, and any semi-transparent areas or shadows at `100%` zoom over **both dark and light neutral UI test surfaces** for halos, white/black fringing, faint opaque edge dust, or harsh cutoff shadows.

### 3.3 Print Poster *(HOLD — Do Not Release to Press)*
- **Target Specs:** `18×24 in` at `300 DPI` (`5400×7200 px`, `3:4` portrait).
- **Color Profile:** **Do not assign or convert to a placeholder CMYK profile.** Keep staged exports in the master's native embedded color profile until the external offset printer supplies its required CMYK ICC profile. Mark any interim layout preview **"NOT PRESS-READY — Pending Printer CMYK Profile."**
- **Format:** Confirm final container (**lossless TIFF** vs. **press-ready PDF**) plus bleed, trim, crop-mark, and ink-limit requirements with the printer before finalizing.
- **Resolution & Orientation Blocker (Confirm Before Export):**
  The `4000×3000 px` (`4:3` landscape) master does **not** meet `18×24 in` (`3:4` portrait) at native `300 DPI`:
  - **Uncropped & tagged at `300 DPI`:** Yields `13.33×10 in` landscape (too small).
  - **Cropped `4:3 → 3:4` (no rotation):** Yields `2250×3000 px` (discards `1750 px` / `43.75%` of width) = **`125 PPI` native** at `18×24 in` (`2.4×` linear upscale to `5400×7200 px`).
  - **Rotated `90°` (or if print spec is `24×18 in` landscape):** Uses `3000×4000 px` = **`~167 PPI` native** (`1.8×` linear upscale to `5400×7200 px`).
- **Compression & QC Notes:**
  - Use lossless output only (no JPEG-style lossy artifacts).
  - After receiving the CMYK profile, perform a single color conversion from the archived master (not from an sRGB web export), soft-proof for gamut/shadow shifts, and confirm whether C2PA metadata survives the printer's accepted file container and prepress workflow.

---

## 4. Metadata & Provenance Policy

Applies to **every derivative export** (web hero, fallback, cutout, and staged/final print file):

| Action | Fields |
| :--- | :--- |
| **REMOVE** | GPS / geolocation tags and local workstation info (local file paths, device/host/OS/user identifiers, and workstation-identifying edit history or local references). |
| **RETAIN** | Embedded **ICC color profile** and **C2PA provenance credentials** (Content Credentials manifest). |

> **Toolchain note:** Do not rely on UI export labels or blanket "strip metadata" flags. Inspect each finished file directly with a metadata inspector and a C2PA validator to verify both stripping and retention. Because cropping, resizing, and color conversion modify the image bytes, verify whether C2PA credentials remain intact and valid for each derivative (or apply the approved derivative-credential step if required by your provenance workflow).

---

## 5. Final Pre-Handoff Verification

### Archive & Metadata (All Assets)
- [ ] `4000×3000 px` finished composites and separate alpha cutouts are archived intact and unmodified.
- [ ] All exports were generated directly from the archived masters.
- [ ] Metadata inspection confirms **no GPS tags** and **no local workstation info** (paths, host/user/device IDs) remain in any export.
- [ ] Metadata inspection confirms the **embedded ICC color profile** is present and correct (`sRGB` for web hero, fallback, and cutout; printer-supplied CMYK profile for final print).
- [ ] C2PA validator confirms **provenance credentials are retained and readable** on every deliverable.

### Web Hero
- [ ] Exact dimensions: `1600×900 px` (`16:9` crop); subject framing verified visually.
- [ ] Both primary modern web format and fallback file exist and match visually.
- [ ] File size is `< 220 KB` (`< 220,000 bytes`) with no distracting banding, ringing, or artifacts.

### Product Cutout
- [ ] Exact dimensions: `1200×1200 px` square with intact transparency and unclipped edges.
- [ ] Visually inspected at `100%` zoom over **both dark and light UI surfaces** with no halos, edge fringing, or stray opaque pixels.

### Print Poster *(Release Gate)*
- [ ] External offset printer's **CMYK ICC profile** received and embedded (no guessed profile used).
- [ ] Orientation confirmed (`18×24 in` portrait vs. `24×18 in` landscape), and either crop/upscale (`125 PPI` cropped or `~167 PPI` rotated/landscape native) is approved in writing **or** a higher-resolution source is supplied.
- [ ] Printer's required file container, bleed/trim area, and crop-mark specs confirmed and applied.
- [ ] C2PA retention confirmed on final print format (or discrepancy explicitly logged and approved before release).
- [ ] Final print file verified at `5400×7200 px` / `18×24 in` @ `300 DPI` (plus any confirmed bleed) and soft-proofed against the supplied CMYK profile.

---

## 6. Open Confirmations Required Before Print Release

1. **Offset printer CMYK ICC profile** (plus any ink-limit requirements).
2. **Poster orientation and resolution decision:** Confirm `18×24 in` portrait vs. `24×18 in` landscape, and approve crop/upscaling from `4000×3000 px` vs. providing a higher-resolution master.
3. **Printer deliverable specs:** Preferred file format (TIFF vs. PDF), bleed, trim/safe margins, and marks.
4. **Pipeline codec confirmation (optional):** Confirm whether the web hero primary format should be **WebP** or **AVIF** (and confirm C2PA support in that format and in the printer's accepted print container).
