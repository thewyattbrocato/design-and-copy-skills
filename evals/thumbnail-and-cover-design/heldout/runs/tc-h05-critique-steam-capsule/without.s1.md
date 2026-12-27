**Verdict: Do not submit as-is.** Three of the five elements violate Valve’s **Steamworks Graphical Asset Rules** for base store capsules (which permit only **game artwork, the game name/logo, and an official subtitle**). Submitting them risks limited store visibility and ineligibility for official Steam sales and events.

### Element-by-Element Audit

| Element | Status | Issue | Where It Belongs Instead |
| :--- | :--- | :--- | :--- |
| **Warm sunlit wheel scene** | **Keep** | Compliant key art; fits the cozy pottery-studio genre immediately. | Stay on the base Header Capsule. |
| **“Kiln & Clay” logo** | **Keep** | Allowed and expected to be clearly legible. | Stay on the base Header Capsule. |
| **Gold starburst: “98% POSITIVE!”** | **Remove (Blocker)** | Prohibited. No review scores of any kind (Steam user percentages or external press scores) are allowed on base capsules. | Let Steam render user reviews natively. Put any *external press* quotes/scores in **Edit Store Page → Description → Reviews** (displays between Recent Events & Announcements and About This Game). |
| **“Indie Fest Nominee” laurel wreath** | **Remove (Blocker)** | Prohibited. Valve bans award names, symbols, and logos on base capsules—covering both the nominee text and the laurel wreath graphic. | Put it in **Edit Store Page → Description → Awards** (supports BBCode text or images; Valve recommends 1–5 key awards; collapsed by default) or mention it in your store description/announcements. |
| **Bright red diagonal ribbon: “25% OFF LAUNCH”** | **Remove (Blocker)** | Prohibited. Discount marketing copy and promo ribbons are banned on base capsules, and Steam already overlays real discount badges automatically. | Configure the launch discount in Steamworks pricing/discounts so Steam displays the native discount badge automatically while it is active. |

---

### Additional Issues Worth Catching Now

- **Artwork Overrides are *not* a workaround:** Steamworks **Artwork / Asset Overrides** are strictly temporary (capped up to 1 month / 30 days depending on type), must localize any added text into every language your game supports, and only cover new playable content (major updates, DLC, seasonal events, battle passes)—not review scores, awards, or discounts.
- **Accuracy & staleness risk on “98% POSITIVE!”:** Hardcoding a percentage goes stale the moment reviews shift, and if the game is still launching (“25% OFF LAUNCH”), verify that rating isn’t pre-launch/demo/playtest feedback presented as live Steam review sentiment.
- **Tone and visual hierarchy:** Removing the starburst, laurel, and bright red diagonal ribbon also solves a real design problem—red discount chrome fights a warm, sunlit, cozy pottery mood and pulls attention away from the **Kiln & Clay** logo and wheel scene.

---

### Final Pre-Submission Check (Needs the Actual Image File)

Because this audit is based on your description rather than the exported file, confirm these visually before uploading:

1. **Dimensions:** Export at **920 × 430 px** (the old 460 × 215 px Header Capsule spec is obsolete for the main store header).
2. **No leftover non-compliant text:** No CTAs (*“Wishlist Now,” “Play Demo”*), release dates, taglines, feature lists, or references to other titles.
3. **Clean focal hierarchy & legibility:** After clearing the three overlays, verify the **Kiln & Clay** logo has strong contrast and remains easily readable both at 920 × 430 px and scaled down in browse/recommendation feeds.

If you want to share the image file (or file path), I can inspect layout, contrast, margins, and small-size legibility directly.
