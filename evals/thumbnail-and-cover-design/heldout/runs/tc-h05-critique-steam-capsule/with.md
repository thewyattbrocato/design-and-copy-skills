**Do not submit yet.** Base Steam store header capsules (920 × 430 px, ~2.14:1) may contain **only** game artwork, the game title/logo, and an official subtitle (if you have one). All three promotional overlays below are prohibited on base capsules and stack five competing elements onto a canvas that needs two.

### Findings (ranked biggest cost to smallest)

1. **Remove the bright red diagonal ribbon ("25% OFF LAUNCH") — hard policy blocker + UI collision**
   - Steam prohibits discount percentages and "On Sale" stickers on base capsules (and they are not eligible for Asset Overrides either).
   - Steam automatically renders your live discount badge and price on store cards, so a baked-in ribbon duplicates UI chrome, risks colliding with bottom/corner overlays, clashes harshly with a warm sunlit palette, and turns misleading the day the launch discount ends.

2. **Remove the gold starburst ("98% POSITIVE!") — hard policy blocker + clutter**
   - Review scores (user or press) are prohibited on base capsules and do not qualify for Asset Overrides.
   - Starbursts break the cozy visual tone and add loud, unreadable noise when scaled down into store rails. If the game is pre-launch, also avoid claiming a review percentage anywhere unless it reflects a real, verified score from a clearly attributed source (such as a public demo or prior release).

3. **Remove the "Indie Fest Nominee" laurel wreath — hard policy blocker + small-scale mush**
   - Award names, symbols, and laurel wreaths are prohibited on base capsules.
   - Thin laurel leaves collapse into blurry artifacts at compact store-list widths. Keep this only if it is a real nomination, and move it off the capsule.

4. **Check grayscale value separation on the logo vs. sunlit wheel scene — feed-scale legibility check**
   - Warm sunlit highlights can wash out bright, gold, or thin logo lettering at small sizes. Convert the cleaned capsule to grayscale and squint: the **Kiln & Clay** logo silhouette should separate sharply from the wheel background behind it, and the capsule's outer edges should separate cleanly from Steam's dark store canvas.

5. **Check reduced-size legibility and edge framing — crop & chrome check**
   - Once stripped down to the wheel scene and logo, test the header capsule shrunk down to browse-card / rail widths (and run the same check on your sibling **small capsule** at actual store-list size) to make sure thin strokes and pottery details still read in under a second.
   - Keep the logo and focal pottery wheel clear of the outer margins and bottom edges where Steam places dynamic price/discount badges and list-view trims.

### What already works

Keep the **warm sunlit pottery-wheel scene + Kiln & Clay logo**. Stripping the three banned overlays drops the composition cleanly to **2 visual elements** (dominant scene + title logo), satisfies Steam's base-capsule rule, and pairs the name with an immediate cozy visual cue of the core mechanic—no subtitle or extra text is needed unless you already have an official subtitle.

### Where to put the removed info instead

| Removed from base capsule | Policy-safe home on Steam |
| --- | --- |
| **25% OFF LAUNCH** ribbon | Steam's native launch discount pricing (auto-rendered badge next to the capsule) |
| **98% POSITIVE!** starburst | Steam's built-in review summary (once live) or dedicated store-page Reviews/Quotes section (only if verified) |
| **Indie Fest Nominee** laurel | Store-page Awards field / About description (using the exact, verified nomination title) |

### Note on Asset Overrides (for future updates)

None of these three items qualify for a Steam **Asset Override**. Overrides are strictly for temporary, **currently available new content** (DLC, major updates, seasonal events), require keeping the game logo prominent, expire automatically (capped at **30 days** under current Steamworks documentation—older guides cited two weeks), and must be localized into at least the languages your game supports on Steam.

- *Assumption:* This audit evaluates your written description rather than an inspected image file, so logo contrast, edge separation, color balance, and exact safe-margin clearance still need a visual check on the exported asset before upload.
- *Spec check:* Confirm live Steamworks Graphical Asset Rules and exact upload dimensions/override limits in the Steamworks partner docs before exporting or scheduling future update overrides, since Steam occasionally revises caps.
