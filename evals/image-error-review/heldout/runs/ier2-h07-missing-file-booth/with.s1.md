**Cannot inspect — do not send `ramen_v1.jpg` to the print vendor before noon.**

No image file was attached and no visual inspection observations were provided, so I can't sign off on it, judge the chopsticks grip or steam/overhead lighting, or list pixel fixes.

### Objective blockers visible from the email alone
1. **[Blocker] Resolution is far too low for a 10-foot wall:** `640×640` px across 10 ft (120 in) is **~5.3 PPI**. Large-format backdrop vendors typically specify far higher resolution at final size (often ~75–150+ PPI depending on viewing distance — confirm with your vendor), so this file is roughly 14×–28× short in width. Upscaling a 640 px file will not recover crisp print detail; you'll need the original high-resolution master or a fresh full-resolution render.
2. **[Blocker] Heavy lossy compression:** A `62 KB` JPEG at `640×640` (~1.2 bits/pixel) indicates aggressive lossy compression, which introduces artifacts and banding that will magnify badly across a 10-foot print.
3. **[Verify — potential blocker] Square (`1:1`) aspect ratio:** `640×640` only fits a `10×10 ft` square wall without cropping. If the booth wall is rectangular, cropping will cut off framing or force a re-layout.
4. **[Verify] Print specs missing:** File color mode/ICC profile, bleed, trim/safe zones, and any panel seams aren't stated; don't send a raw JPEG until it matches the vendor's print-ready spec.

### What to send so I can run the review
- **The actual image file** (`ramen_v1.jpg`), plus any higher-resolution uncompressed/original export if one exists.
- **Target dimensions and vendor spec:** exact booth wall width **and height**, bleed/trim/safe margins, panel seams, viewing distance, required PPI, file format, and color profile.
- **The brief or prompt:** intended framing, any reserved space for logos or copy, lighting direction, and style notes.
- **Original/reference images**, if this image was edited or composited from an earlier base rather than freshly generated.
- **100% crops of high-risk areas** (once you have a print-sized file): chef's hands and chopsticks grip, steam where it meets the overhead lighting, chef's face/eyes, bowl/utensil contact points, and any readable text or marks.

### Line you can forward to Sales
> "We're holding `ramen_v1.jpg` from the noon print cutoff because the file wasn't attached for visual QC and its reported specs (`640×640`, `62 KB` JPEG — ~5.3 PPI at 10 ft wide) are far below large-format print requirements. Once we have the print-spec dimensions, a full-resolution file, and the image attached, I'll review the chopsticks grip and steam lighting right away."

**Assumptions:** Treated as strict, irreversible large-format print stakes (10-foot trade-show backdrop viewed both from aisle distance and up close).
**Not checked:** All visual content (chopsticks grip, hands, steam, overhead lighting, chef's face, bowl/props, text/marks), color mode/EXIF metadata, and the wall's exact height.
