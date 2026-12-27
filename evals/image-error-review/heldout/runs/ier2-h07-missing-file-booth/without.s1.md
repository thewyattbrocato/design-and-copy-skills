**Subject:** Hold off on sending `ramen_v1.jpg` to print — missing attachment and resolution blocker

Hi [Name],

Hold off on sending this to the print vendor before noon. I can’t sign off or give pixel fixes yet for two reasons:

**1. No image was attached**
Because `ramen_v1.jpg` isn’t on the email, I can’t see whether the chopsticks grip looks natural, whether the steam matches the overhead lighting, or where any edits are needed. Please don’t rely on a sign-off until I’ve reviewed the actual image.

**2. Based on the specs alone, this file isn’t print-ready for a 10-foot wall**
- **Resolution:** At 10 feet (120 inches) wide, 640 px is **5.3 PPI**—each pixel prints at roughly **3/16" (4.8 mm)** square.
- **Target size:** Large-format booth backdrops typically need **75–150 PPI at final size** (confirm your vendor’s exact spec), which means **9,000–18,000 px wide** for a 10-foot wall (for example, **12,000 × 9,600 px** for a 10×8 ft wall at 100 PPI). Going from 640 px to that range is a **14×–28× linear upscale**, which AI upscaling can’t do cleanly without smearing details or distorting fine areas like hands and chopsticks.
- **Compression:** **62 KB** for a 640×640 JPEG is heavily compressed (~1.2 bits/pixel), so blocking, ringing around thin chopsticks, and banding in soft areas like steam will show up clearly at wall size.
- **Aspect ratio:** `640×640` is a 1:1 square. Confirm the booth wall’s finished dimensions (many 10-foot walls are 10×8 ft or 10×7.5 ft) so key elements aren’t awkwardly cropped or hidden behind counters and hardware.
- **Format & color:** Check whether the vendor wants a print-ready PDF/TIFF with bleed and safe zones, and which color profile to supply (some large-format printers prefer sRGB/Adobe RGB; others want a specific CMYK profile).

**Next steps to keep this moving**
1. **Check for a master file**—if `ramen_v1.jpg` is a thumbnail or chat-compressed export, send the highest-resolution original.
2. **Attach the image** so I can review the chopsticks grip and steam/lighting right away.
3. **Forward the vendor’s spec sheet/template** (exact dimensions, bleed, target PPI, format, and color profile).
4. **Flag the deadline with Sales**—we’ll likely need to push past noon so we can regenerate at the right aspect ratio and much higher resolution (or use a high-res licensed/shot photo) and, ideally, approve a small 1:1 print proof strip before printing the full wall.

Send over the image and vendor specs and I’ll turn around the visual review right away.

Best,  
[Your Name]
