**Verdict: Do not submit as-is — cut all three overlays.** Steam allows **only** game artwork, the game title, and an optional official subtitle on base store capsules (header, main, small, and vertical).

### Ordered findings (biggest cost to smallest)

1. **Bright red diagonal ribbon (`"25% OFF LAUNCH"`) — Cut (policy ban + stale-asset risk + mood clash).**
   Discount percentages and "On Sale Now" ribbons are prohibited on base Steam capsules. Baking a launch discount into the art also becomes inaccurate once the sale ends, and a harsh red diagonal slices across a cozy focal scene while competing with Steam's own store discount badge.
   - **Move to:** Steam's native pricing/discount configuration so the store renders the live sale badge automatically.

2. **Gold starburst (`"98% POSITIVE!"`) — Cut (policy ban + clutter + unstable claim).**
   Review scores (user or press) and starbursts are prohibited on base capsules and hurt legibility at small list sizes. User review percentages also fluctuate, so hard-coding one into artwork creates an ongoing accuracy problem.
   - **Move to:** Steam's dedicated store-page review summary and description sections.

3. **`"Indie Fest Nominee"` laurel wreath — Cut (policy ban + small-scale noise).**
   Award names and laurel wreaths are prohibited on base capsules, and fine wreath branches collapse into visual mush on Steam's smallest horizontal capsules.
   - **Move to:** Your store page's awards/about section (listing only awards or nominations you have actually received).

4. **Sunlit wheel scene + `"Kiln & Clay"` logo — Check value separation and tiny-size legibility.**
   Warm, sunlit scenes can flatten into murky mid-tones when shrunk and viewed in grayscale.
   - **Verify:** Squint at (or convert to grayscale) the bare artwork + logo at Steam's smallest horizontal capsule size. Make sure the wheel/pottery focal silhouette (roughly 40–60% of the frame) and `"Kiln & Clay"` title separate cleanly via light-vs-dark value, thin letterforms/serifs do not break up, and outer edges read cleanly against both dark and light store backgrounds.

### What already works (keep)

- **Warm sunlit wheel scene + `"Kiln & Clay"` logo:** Once the three overlays are removed, you have a clean 2-element base capsule that communicates the cozy pottery-studio setting at a glance without clutter or redundant taglines. Add a subtitle only if it is an official part of the game's title and stays legible at small-capsule size.

### Only valid exception for overlay text

Do not use a Steam **store asset override** for discounts, review scores, or award laurels. Overrides are reserved for temporary text describing genuinely new, currently available content (such as DLC, a major update, or an in-game event), capped at **30 days** and **required to be localized** into at least the languages your game supports on Steam.

---
- *Visual check note:* No image file was attached, so this audit covers the described elements only — run a grayscale and small-scale check on the exported header and small capsules before uploading.
- *Spec check note:* Verify current Steamworks graphical-asset rules and override limits right before submission (older guides cited a two-week override cap; current guidance is up to 30 days).
