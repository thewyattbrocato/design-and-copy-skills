**Subject:** Re: Ramen hero photo for 10-ft booth — hold print handoff (attachment missing + resolution blocker)

Hold off on sending this to the print vendor before noon — I can't sign off for two reasons:

**1. No image attached, so I can't do the visual review yet**
`ramen_v1.jpg` wasn't attached to your email. Without seeing it, I can't check whether the chopsticks grip looks natural, verify whether the steam matches the overhead lighting, or give you exact pixel fixes.

**2. Based on the file specs alone, it can't go to print at 10 feet**
- **Resolution:** A 10-foot wall is **120 inches** wide. At `640 × 640` px, that prints at **~5.3 PPI** — every pixel stretches to **3/16 of an inch (~4.8 mm)** wide. Even a lenient large-format fabric backdrop usually requires **72–100 PPI** at full size (8,640–12,000 px wide), and **100–150 PPI** (**12,000–18,000 px wide**) is standard for sharper close-up viewing.
- **Compression:** At **62 KB** across 409,600 pixels (~0.15 bytes / ~1.2 bits per pixel), this is a heavily compressed lossy JPEG — expect visible artifacts/banding on gradients like steam and broth once enlarged. *(Double-check that this isn't a preview or thumbnail rather than the original master.)*
- **Upscaling won't save it cleanly:** Going from 640 px to 12,000–18,000 px is a **~19×–28×** linear upscale from a heavily compressed source, which typically produces smeared/invented detail (especially on hands, chopsticks, and steam) and won't fix bad grip geometry or mismatched lighting.
- **Aspect ratio:** `640 × 640` is **1:1 square**. Confirm the exact wall height — if the wall is rectangular (e.g., 10 × 8 ft), placing a square image will require heavy cropping or outpainting so key elements aren't cut off.

**Next steps**
1. **Pause the vendor handoff** and give Sales a heads-up now so they can check whether the noon deadline has flex or needs a placeholder notice.
2. **Send the image** (or the full-resolution master/source file if one exists) so I can review the chopsticks grip, steam lighting, and flag any exact visual fixes.
3. **Share the print vendor's spec sheet:** exact width × height, bleed/safe zones (plus where text, logos, or podiums will sit), required PPI at full scale, accepted file format (TIFF/PDF/PSD), and color profile (e.g., sRGB vs. CMYK/ICC).
4. **Plan for a print-ready replacement:** Either regenerate/export natively at the wall's exact aspect ratio and much higher resolution (in a lossless format like PNG/TIFF), or swap to a licensed high-resolution photo if the generator can't deliver clean print resolution on this timeline.

Once you attach the image and confirm the wall/vendor specs, I'll send the visual notes right back.
