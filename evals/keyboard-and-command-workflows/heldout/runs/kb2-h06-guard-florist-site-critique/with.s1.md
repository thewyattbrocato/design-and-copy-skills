**Assumption:** Most visitors to Juniper & Stem are occasional local shoppers making brief visits—heavily on phones, plus a mix of Mac and Windows desktops—to check seasonal bouquets, hours, directions, delivery eligibility, or submit a one-off wedding inquiry. They are not repeat desktop power users spending long sessions inside an app.

### Bottom line

Drop the entire shortcut layer. Do **not** ship a command palette, a `⌘K` header badge, `j`/`k` photo shortcuts, `g w`/`g h` chords, or even a pared-down shortcut guide as a compromise.

**What works in the pitch:** Two instincts are solid. First, **flower care** and **delivery zones** genuinely matter to customers and deserve a clear home. Second, wanting the site to feel **fast** is the right goal—it just comes from fast-loading pages, optimized photos, minimal JavaScript, and direct navigation, not web-app chrome.

---

### Critique (worst first)

1. **Command palette with nested subpages for flower care and delivery zones**
   - **Why it fails:** Putting essential buying info inside a hidden, multi-step modal makes a tiny site harder to use. Shoppers cannot easily discover it by glancing at the page, bookmark it, or text a direct link to a partner or wedding planner. It also makes no sense on a phone, and a 4-page site (even 6 with care and delivery) does not have enough content to need search or nested command menus.
   - **Fix:** Give flower care and delivery zones plain, scannable pages or sections linked directly from the bouquets page, the hours/directions page, and the footer.

2. **Persistent "Press ⌘K to search" badge in the header**
   - **Why it fails:** It spends prime header space advertising a developer-style shortcut to neighborhood flower shoppers who have no reason to use it. The `⌘` glyph is Mac-only (wrong for Windows visitors and meaningless on touchscreens), and adding a fake or unnecessary search trigger creates visual clutter on a site whose entire map fits comfortably in a single row.
   - **Fix:** Cut the badge completely. Keep the header calm with the brand name, the main page links, and a clear visual path to bouquets or wedding inquiries.

3. **`j`/`k` navigation through bouquet photos**
   - **Why it fails:** Almost no casual shopper expects or learns Vim-style movement keys to look at flowers, and the bindings do nothing on phones. Bare single-letter shortcuts also risk colliding with screen-reader reading keys and misfiring when someone interacts with the Weddings form or bumps a key. Under WCAG 2.1.4, unmodified single-character shortcuts create extra obligations (turning them off, remapping with a modifier, or limiting them to a focused control) for a feature your visitors do not need.
   - **Fix:** Show bouquets in a clean, scrollable grid where tapping or clicking opens details. If you include an enlarged photo viewer, provide visible Previous, Next, and Close buttons plus native touch swipe and standard browser keyboard controls.

4. **`g w` / `g h` two-key navigation shortcuts**
   - **Why it fails:** Sequential chords only pay off when someone bounces between many views dozens of times a day. Here, all four destinations are already sitting visibly side by side at the top of the screen—memorizing `g w` for Weddings or `g h` for Home saves no meaningful effort while introducing hidden behavior and the same bare-letter collision risks.
   - **Fix:** Make all four destinations standard links (`<a>`) with clear, concise labels in the header and footer so visitors can click, tap, or reach them with native `Tab`, `Enter`, `Space`, and scrolling.

---

### What to build instead

Ship a lightweight, content-first public site with plain navigation and standard browser behavior:

- **Header:** Logo/shop name plus four direct links—**Home**, **Seasonal Bouquets**, **Weddings**, and **Hours & Directions**—collapsing cleanly into a simple menu button on phones. No search box, no `⌘K` pill, no keycap hints.
- **Home:** Clear neighborhood identity, today's hours at a glance, a prominent link to **Seasonal Bouquets**, a short callout on delivery coverage linking to the full details, and a quiet invitation to inquire about **Weddings**.
- **Seasonal Bouquets:** Fast-loading, responsive photo grid with bouquet name, price, availability, and direct links to **Flower Care** and **Delivery Zones** right where buyers look for them.
- **Weddings:** Short, accessible inquiry form with visible labels, clear inline errors, and nothing intercepting keystrokes while someone writes out dates and event details.
- **Shop Hours & Directions:** Plain-text address with a map link, click-to-call phone number, weekly and holiday hours, parking/pickup notes, and the **Delivery Zones** breakdown (zip codes, neighborhoods, fees, or cutoff times).
- **Footer:** Repeat the four main links alongside direct links to **Flower Care** and **Delivery Zones**, plus address, phone, and hours—so any visitor who scrolls to the bottom gets answers in one tap.

This keeps the site genuinely fast on both phones and desktops, makes every piece of flower and delivery info immediately findable and shareable, and matches how real florist customers browse.
