**Recommendation: drop the entire keyboard-shortcut layer and command palette.** Do not ship a scaled-down compromise either—no `⌘K` command palette, no keycap badges, no `j`/`k` navigation, no `g w` / `g h` chords, and no shortcut reference guide.

*Assumption:* Juniper & Stem serves occasional local visitors—mostly on phones and tablets alongside mixed macOS, Windows, and Linux desktops—checking hours, browsing bouquets, or submitting one short wedding inquiry, not daily desktop power users working across long sessions.

### What works in the pitch
- **The instinct to care about speed and friction.** A neighborhood shop site should feel crisp and responsive.
- **Spotting two missing topics.** **Flower care** and **delivery zones** are genuinely useful information shoppers look for—they just need a visible home on the site, not a modal subpage.

### Critique (worst to least severe)

1. **Hiding flower care and delivery zones inside nested command-palette subpages.**
   This actively hurts real shoppers. Burying answers people actually come looking for inside a modal means casual scanners, phone visitors, and search engines never see them. On a four-page site there is also almost nothing to search, so a nested modal adds steps and hides content instead of speeding anything up.

2. **Binding `j`/`k` to step through bouquet photos.**
   Unmodified single-letter keys are the riskiest part of the pitch: they can clash with screen-reader navigation keys and risk interfering with typing (especially on a site with a wedding inquiry form). Satisfying WCAG 2.1.4 requires extra safeguards—letting users turn bare single-character shortcuts off, remap them with a modifier, or limit them to a focused control—which is pure overhead for a pattern casual visitors will not discover and phone users cannot use.

3. **A persistent `"Press ⌘K to search"` badge in the header.**
   It adds visual noise to a calm florist header, promises a search capability a four-page site does not need, makes no sense on touchscreens with no keyboard, and hard-codes macOS's `⌘` glyph even though desktop visitors use other operating systems too.

4. **`g w` / `g h` two-key navigation chords.**
   Visitors who drop by occasionally to order flowers or check Sunday hours will never memorize two-key sequences. With only four destinations, visible navigation links are already one tap or click away—faster and clearer than any chord.

*Root issue:* “Fast like a modern web app” borrows power-user chrome built for dense, repeat-use desktop tools. On a four-page local shop site, speed comes from instant page loads and obvious labels—not hidden keyboard commands.

### What to build instead

- **Plain, visible navigation:** Put `Home`, `Seasonal Bouquets`, `Weddings`, and `Shop Hours & Directions` (or a shorter nav label like `Hours & Directions`) in a clean header using standard `<a>` links, a clear current-page state, and a simple mobile menu or clean wrap at narrow widths. Keep the header free of search pills and keycap badges.
- **Give flower care and delivery zones real, visible homes:**
  - Place **Delivery Zones** directly on **Seasonal Bouquets** or **Shop Hours & Directions** (or link to an anchor on the page from the footer and homepage), listing neighborhoods/ZIP codes, delivery windows, and cutoffs plainly.
  - Place **Flower Care** as a scannable section or simple expandable block right below the gallery on **Seasonal Bouquets** (or make `Care & Delivery` a plain fifth page if the content grows). Both stay readable, linkable, and indexable.
- **Touch-friendly Seasonal Bouquets gallery:** Use a responsive photo grid with native scrolling, crisp captions, and clear inquiry/order buttons. If you include an enlarged photo view, give it visible **Previous**, **Next**, and **Close** buttons plus touch swipe—and let the browser handle standard `Tab`, `Enter`, `Space`, and scrolling without custom letter keys.
- **Frictionless Weddings form & Shop Hours & Directions:**
  - On **Weddings**, use a short, clearly labeled form with visible `<label>` elements, generous touch targets, clear inline error messages, and one primary submit button.
  - On **Shop Hours & Directions**, put hours, a tappable street address / map link, a clickable `tel:` link, and pickup/delivery notes right at the top so visitors on the go get answers in one tap.
- **Real speed and baseline keyboard support:** Optimize and properly size bouquet photography, keep JavaScript minimal so pages load immediately, use semantic HTML headings and descriptive image `alt` text, and preserve logical `Tab` order with visible focus rings. That makes the site genuinely fast for every visitor—on desktop, phone, and assistive tech alike.
