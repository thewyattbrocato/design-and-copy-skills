**Verdict: Do not submit as-is.** Three of the five elements on your base Header Capsule violate Steamworks Graphical Asset Rules—leaving them in risks limiting store visibility, losing eligibility for Steam sales/featuring, or needing changes before release. Removing them will also make the capsule look far more cohesive for a cozy game.

> *Scope note:* This audit covers your **described elements** (no image file was attached). After cleaning it up, you should still visually inspect the exported file for contrast, safe margins, and downscaled legibility.

---

### Element-by-Element Audit

| Element | Status | Issue | Action |
| :--- | :--- | :--- | :--- |
| **Warm sunlit wheel scene** | **Keep** | Compliant core artwork; strong cozy craft signal | Keep, ensuring a quiet/lower-contrast zone behind the logo |
| **"Kiln & Clay" logo** | **Keep** | Compliant title/logo | Keep as the sole text and primary focal point |
| **Gold starburst: `"98% POSITIVE!"`** | **Remove (Blocker)** | Banned review score; unsourced/pre-launch accuracy risk; non-localized text | Delete from all capsules; verify source before using anywhere |
| **`"Indie Fest Nominee"` laurel wreath** | **Remove (Blocker)** | Banned award name/symbol/logo | Delete from all capsules; move real nomination to Steamworks **Awards** |
| **Red diagonal ribbon: `"25% OFF LAUNCH"`** | **Remove (Blocker)** | Banned discount copy; goes stale post-launch; clashes harshly with cozy art | Delete from all capsules; schedule the Launch Discount in Steamworks |

---

### Why the Three Flagged Elements Must Come Off

1. **Gold starburst (`"98% POSITIVE!"`) — Rule Violation + Accuracy/Trust Risk**
   - **Steamworks rule:** Base store capsules cannot display review scores of any kind (Steam user ratings or external press scores).
   - **Pre-submission accuracy:** If this is a pre-launch capsule, there are no Steam launch reviews yet—an unsourced `"98% POSITIVE!"` reads as misleading or a placeholder unless it cites a specific source (e.g., demo/playtest feedback or press). Even post-launch, percentages fluctuate and go stale.
   - **Where it belongs:** Let Steam display your user review score natively. If you have verifiable *external press* reviews/quotes, add them in **Steamworks → Store Page → Description tab → Reviews** (with organization name, quote, score, and link).

2. **`"Indie Fest Nominee"` laurel wreath — Rule Violation + Verification Check**
   - **Steamworks rule:** Award names, symbols, and logos—including laurel wreaths—are prohibited on base capsules.
   - **Copy precision:** `"Indie Fest Nominee"` sounds generic on its own. Confirm the official festival/event name, year, and category before listing it on your page (and keep `"Nominee"` accurate—don't imply a win).
   - **Where it belongs:** Add it in **Steamworks → Store Page → Description tab → Awards** (renders collapsed by default below Reviews, supporting text or BBCode images).

3. **Bright red diagonal ribbon (`"25% OFF LAUNCH"`) — Rule Violation + Brand/Visual Clash**
   - **Steamworks rule:** Discount copy (`"25% OFF"`, `"On Sale Now"`, etc.) and sale ribbons are strictly banned on base capsules—and you **cannot** bypass this with a temporary Asset Override either.
   - **Visual & genre mismatch:** A bright red diagonal corner ribbon breaks the warm sunlit pottery palette, competes with the `"Kiln & Clay"` logo, and signals clearance/mobile-ad energy instead of a calm, handmade studio game.
   - **Staleness & pricing note:** Steam launch discounts run **7–14 days** (max **40%**, with Valve typically suggesting 10–15%; a 30-day cooldown follows before another custom discount), so baking it into base art immediately dates the capsule. Double-check that **25%** is an intentional launch anchor before locking it in.
   - **Where it belongs:** Configure it pre-release on your **Steamworks app landing page (right-hand side, below the intended release date)**. Steam automatically renders the green discount badge and strikethrough price.

> **Don't move these to Asset Overrides:** Temporary **Asset Overrides** (check the current time cap in Steamworks—current rules reference a 14-day max for text overrides, with older docs citing 30 days) are only for major content updates, new DLC, seasonal events, or tournaments, and must be localized into all languages your game supports. Review scores, awards, discounts, and CTAs are still disallowed there.

---

### Visual & Craft Checks (For the Clean Version)

Because your sunlit wheel scene is carrying the whole capsule once the clutter is gone:
- **Logo contrast over warm light:** Sunlit scenes often blow out gold/cream/tan lettering. Ensure there is enough value separation (subtle vignette, darker backdrop behind the type, or crisp outline/shadow) so `"Kiln & Clay"` pops instantly.
- **Scale & thumbnail legibility:** Check readability at Steam's auto-downscaled sizes—especially small recommendation slots and the companion **Small Capsule (`462 × 174 px`)**.
- **Safe margins:** Keep the logo comfortably inside the frame edges so Steam UI overlays (like wishlist/price/discount badges in browse views) never collide with the title.

---

### Pre-Submission Fix Order

1. **Strip all three overlays** (starburst, laurel wreath, red ribbon) so the base Header Capsule shows *only* the sunlit pottery-wheel art and the `"Kiln & Clay"` logo (plus an official subtitle, if you have one).
2. **Export at `920 × 430 px`** and apply the same clean-capsule rule to your other core store capsules:
   - Small Capsule: `462 × 174 px`
   - Main Capsule: `1232 × 706 px`
   - Vertical Capsule: `748 × 896 px`
3. **Re-home valid info in Steamworks** (Launch Discount under intended release date; verified nomination in **Description → Awards**; verified press reviews in **Description → Reviews**).
4. **Drop the exported image path here** if you'd like a visual pass on logo contrast, color harmony, framing, and downscaled legibility before submitting.
