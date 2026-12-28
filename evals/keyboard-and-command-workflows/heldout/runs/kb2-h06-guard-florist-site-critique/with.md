**Assumption:** Visitors are mostly occasional local shoppers on a mix of phones and desktop computers (macOS and Windows), visiting briefly with low repeat frequency and low action stakes outside of submitting a wedding inquiry.

### Verdict

**Cut the entire shortcut layer.** A command palette, `j`/`k` cursoring, `g`-chord navigation, and a header `⌘K` badge belong in dense, repeat-use desktop work tools where people run the same actions across long sessions — not on a 4-page neighborhood florist site. Do **not** keep a toned-down command palette, keycap badges, or a shortcut cheat sheet as a compromise.

---

### What works in the pitch

The designer caught two real things:
- **Flower care** and **delivery zones** are genuinely useful information shoppers look for.
- Wanting the site to **feel fast** is the right instinct — speed just comes from fast loads and obvious navigation, not keyboard chrome.

---

### Critique (ranked worst first)

1. **`j`/`k` navigation through bouquet photos**
   - Unmodified single-letter shortcuts do nothing on phones and create real friction on desktop: they can clash with screen-reader quick-navigation keys and risk misfiring when a visitor is trying to type (for example, on the Weddings form).
   - Under WCAG 2.1.4, bare single-character shortcuts also require a way to turn them off, remap them, or restrict them to a focused control — extra complexity and maintenance for a feature florist shoppers won't use.
   - **Fix:** Drop `j`/`k`. Use a plain photo grid where clicking or tapping opens a larger view with visible Previous, Next, and Close controls (and touch swipe on mobile).

2. **Command palette with nested subpages for flower care and delivery zones**
   - Burying practical buyer info (can you deliver to my neighborhood? how do I keep these stems fresh?) inside a modal launcher with nested subpages makes those answers *harder* to find, not easier.
   - Visitors have to discover that a palette exists, open it, and navigate inside it — and it breaks down for casual browsers, mobile users, and direct links you might want to text or share.
   - **Fix:** Put both topics visibly on the actual pages and link to them in plain text.

3. **Persistent `"Press ⌘K to search"` badge in the header**
   - Adds visual clutter and desktop software jargon to a calm neighborhood brand.
   - The `⌘` symbol assumes macOS, sending the wrong cue to Windows visitors and making no sense on touch devices.
   - All four destinations already fit in one glance in the header; advertising search for a 4-page site promises more than the site holds.
   - **Fix:** Remove the badge entirely — no header pill, no floating trigger, and no search bar unless the catalog genuinely outgrows a browsable page.

4. **`g w` / `g h` two-key shortcuts**
   - Sequential two-key chords are learned only by people using the same app dozens of times a day. Nobody visits a local florist site often enough to memorize shortcuts for four pages when the links are already visible.
   - **Fix:** Remove all custom chords and rely on standard links.

---

### What to build instead

Ship a calm, obvious 4-page site using plain semantic HTML (`<nav>`, `<a href>`, `<button>`, `<label>`) so standard browser keyboard access (`Tab`, `Enter`, `Space`, native scrolling) works automatically:

- **Header navigation:** Four plain, visible links — **Home**, **Seasonal Bouquets**, **Weddings**, and **Hours & Directions** — with comfortable tap targets on mobile (either visible in a simple top row or a clear menu toggle).
- **Home:** Clear hero photo and short intro, primary link to Seasonal Bouquets, and a compact preview of hours, address, and a link to Hours & Directions.
- **Seasonal Bouquets:** Responsive photo grid with optional click/tap enlargement (visible Previous, Next, and Close buttons, plus swipe on touch), followed by a visible **Flower Care** section on the same page.
- **Weddings:** A short, clearly labeled inquiry form with native inputs, plain validation, and one clear submit button.
- **Hours & Directions:** Shop hours, phone number, address, map/directions link, and a visible **Delivery Zones** section right on the page.
- **Footer:** Repeat hours, address, and phone number, with direct anchor links to Flower Care and Delivery Zones.
- **How to actually make it feel fast:** Compress and properly size bouquet photos, keep JavaScript minimal so pages load right away, give clickable elements crisp hover and focus states, and put the answers visitors came for directly on screen.
