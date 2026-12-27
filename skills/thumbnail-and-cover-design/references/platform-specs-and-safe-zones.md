# Platform specs, safe zones, and policy rules

Verify live platform documentation before high-stakes launches, since upload limits shift over time. The figures below reflect official guidelines as published; treat layout percentages and preview widths as starting points.

## YouTube long-form and Shorts thumbnails

- **Aspect ratio and dimensions:** 16:9 recommended for long-form videos (up to 3840 x 2160 px recommended; minimum width 640 px). Vertical portrait (2160 x 3840 px recommended) for Shorts.
- **Format and size:** JPG or PNG (avoid GIF for static crispness); up to 50 MB on desktop Studio uploads (mobile limits can differ). Keep exports crisp in sRGB.
- **Real display sizes:** As small as ~120 to 160 px wide in mobile feeds and recommendation rails, larger on desktop home and TVs. Design for the small feed first.
- **Overlay danger zones (avoid placing faces, numbers, logos, or key words here):**
  - Bottom-right corner: duration timestamp pill (roughly the right fifth and bottom fifth at mobile size).
  - Top-right corner: hover controls ("Watch later" / "Add to queue") on desktop.
  - Bottom edge strip: red watch-progress bar on partially viewed videos.
  - Outer corners and thin border margin: subtle rounded clipping and feed-theme edges. Keep essential detail inside the central ~78 to 80% safe zone.
- **Policy and synthetic media:**
  - Thumbnails must match what is actually inside the video; misleading or sensational clickbait violating community guidelines risks thumbnail removal, age restriction, or strikes.
  - Using generative AI as production assistance solely to create or refine a thumbnail does not by itself trigger YouTube's altered-content disclosure label, provided the image stays truthful and compliant with community policies.
- **Split testing (built-in Test & Compare):** Supports up to 3 variants per eligible video. Judge winners on **watch-time share** (downstream retention and satisfaction), not click-through rate alone.

## Podcast cover art (Apple Podcasts, Spotify, RSS)

- **Canvas and ratio:** Strict 1:1 square. Preferred master is **3000 x 3000 px** (Apple accepts 1400 x 1400 to 3000 x 3000 px; Spotify accepts a wider range, so 3000 x 3000 satisfies both).
- **Color space and transparency:** **RGB / sRGB only** (never CMYK). Solid opaque background with **no transparency or alpha channel** — directories reject transparent source files.
- **File size and format:** JPEG or PNG. Keep final RSS-linked exports **under 512 KB** where host/directory limits apply (compress JPEG quality around 80 to 90% and re-check small-type sharpness).
- **Real display sizes and margins:** Often shown at **55 to 60 px** in mini-players, lists, and lock screens, with rounded corners applied by the app (do not bake rounded corners or transparent cutouts into the master file). Keep show title and mark well inside outer margins (roughly 8 to 10% inset starting point).
- **Content discipline:** Keep only the show title (short, bold, readable tiny) and a distinct visual mark or image. Leave out episode numbers, "new every Tuesday", host bios, microphone clip-art, and microscopic taglines.

## Social link-preview cards (`og:image`)

- **Universal master:** **1200 x 630 px** (1.91:1 ratio).
- **Cross-platform crop behavior:**
  - Facebook / Meta: native 1.91:1 (1200 x 630).
  - LinkedIn: 1200 x 627 (near-identical; ~3 px vertical difference).
  - X (Twitter) large card: often closer to 16:9 / 2:1, trimming roughly 15 to 22 px from top and bottom (or side edges depending on card type).
  - Chat apps, Slack embeds, and secondary grid views: may display smaller thumbnails or crop closer to **center-square (1:1)** or 3:2.
- **Safe core:** Center key title text, product name, and focal mark inside roughly the **central 1080 x 600 px** (or inner ~80% box); when square crops matter, keep the primary recognizable mark inside the central square band so clipped sides never break the identity.
- **Format and weight:** PNG for crisp vector/UI/type cards, JPEG for photographs. Target under ~1 MB (ideally ~200 to 350 KB for fast mobile previews).
- **HTML metadata and cache hygiene:**
  - Declare `og:image`, `og:image:width` (1200), `og:image:height` (630), `og:image:alt` (concise visual description), and `twitter:card` (`summary_large_image`).
  - Always inspect updated URLs through platform debug/cache-refresh tools (Meta Sharing Debugger, LinkedIn Post Inspector, X preview checks, and a test Slack/chat paste) because link crawlers cache old cards aggressively.

## Newsletter and article covers (e.g., Substack, blogs, courses)

- **Post/social preview:** 1200 x 630 px (1.91:1) master, keeping focal content centered because archive grids frequently crop to **3:2** or compact squares.
- **Publication/series square cover:** 600 x 600 px minimum (1:1); scale up cleanly (e.g., 1200 x 1200+ for retina crispness).
- **Headers vs. covers:** Email banners (wide strips like ~5:1) and publication wordmarks serve a different slot from clickable post previews; do not shrink a wide header strip into a feed thumbnail.

## Store capsules and app-store graphics

### Steam store graphical assets
- **Base capsule rule (strict):** Base store capsules (header, main, small, vertical) may contain **only**:
  1. Game artwork
  2. The game title
  3. An official subtitle
- **Prohibited on base capsules:** Review scores (user or press), award names or laurel wreaths, discount percentages or "On Sale Now" ribbons, calls to action ("Wishlist Now", "Play Free"), cross-promotions for other games, and unrelated slogans or quotes. Review scores and press quotes belong in dedicated store-page sections, never on the capsule graphic.
- **Artwork / asset overrides (exception):** Temporary promotional text describing genuinely new, currently available content (DLC, major update, event) requires a **time-limited store asset override** (maximum **30 days** under current Steamworks documentation; older guides cited two weeks) and **must be localized** into at least the languages the game supports on Steam. Verify the live limit before scheduling a campaign.
- **Small-capsule check:** Test the smallest horizontal capsule at actual store-list size; decorative details and thin serif titles collapse fast.

### Google Play Store feature graphic
- **Specs:** Exact **1024 x 500 px**, JPEG or 24-bit PNG with **no alpha channel / transparency**, max 15 MB.
- **Safe area and occlusion:** Serves as the video cover when a preview video is linked. Leave roughly 15% breathing room around outer edges against promotional crops, and keep essential text, faces, and logos **out of the exact center**, where the circular play button sits.

### Apple iOS app marketplace preview poster frame
- Still frame chosen from the uploaded 15 to 30 s preview video (defaults to 5 s unless overridden manually). Keep captions and key UI inside central horizontal and vertical bounds, clearing roughly the outer 10 to 15% top/bottom edges where store chrome or device masks appear.
