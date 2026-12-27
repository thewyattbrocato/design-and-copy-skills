**Pass on the pitch.** It borrows power-user shortcuts built for high-frequency productivity apps (Linear, GitHub, Raycast) and drops them onto a low-frequency, 4-page neighborhood retail site.

Shortcuts trade **first-time discoverability** for **repeat-use speed**. Most florist visitors arrive once in a while—often on a phone, looking for hours, directions, delivery eligibility, a gift bouquet, or wedding availability—and spend a couple of minutes total. There is no power-user base to pay back the learning curve, and with four pages, every destination already fits in plain sight in a single click. The result feels more like a developer tool than a neighborhood florist—and actually makes key info *harder* to find.

---

### Critique by Proposal

| Severity | Pitch item | Why it hurts Juniper & Stem |
| --- | --- | --- |
| **Critical** | **Command palette with nested subpages for flower care & delivery zones** | Hides core buyer/recipient questions behind an unfamiliar modal. Invisible to casual visitors, mobile users, and search engines, and produces no shareable URL (you can't text a delivery-zone link or print a QR code for flower care on a bouquet wrap). |
| **High** | **Persistent `Press ⌘K to search` header badge** | Wrong platform symbol (`⌘` is Mac-only; Windows/Linux/Chromebook users use `Ctrl`), useless on phones/tablets where much of local-search traffic lands, and wastes header space to promise search on a 4-page site where scanning 4 links is strictly faster than typing a query. |
| **High** | **`j`/`k` navigation through bouquet photos** | Global printable-key shortcuts fail **WCAG 2.1 SC 2.1.4** (Level A) unless users can turn them off, remap them, or they are scoped strictly to a focused widget. They risk intercepting speech input, screen-reader habits, and form typing (especially the Weddings inquiry form), and no florist shopper expects Vim bindings. |
| **Medium** | **`g w` / `g h` two-key shortcuts** | Zero payoff: clicking the visible word **Weddings** takes less effort than memorizing a chord. Also introduces a stateful pending-key buffer/timeout to maintain and test, and as global printable-letter sequences they still trigger SC 2.1.4 concerns unless disabled/remapped. |

**Worth keeping from the junior designer's instincts:** wanting the site to feel snappy, making flower care and delivery zones easy to reach, and giving bouquet photos smooth keyboard-friendly browsing. Keep those three goals—just use standard retail/web patterns instead of SaaS chrome.

---

### What to Build Instead

#### 1. Navigation & URL Map
Keep the **top nav to 4 plain links**, visible on every page, with zero modal search chrome:
- **Header (desktop):** `Juniper & Stem` wordmark + `Home` · `Seasonal Bouquets` · `Weddings` · `Hours & Directions`
- **Header (mobile):** Wordmark + accessible `Menu` button (plus easy-to-tap phone/directions links inside). Include a visually hidden **Skip to content** link on first `Tab` press—the one global keyboard feature every site actually needs.
- **Give flower care and delivery zones real URLs** instead of burying them in a palette (keeping top nav clean at 4 items while keeping both crawlable, bookmarkable, and shareable):
  - **`/flower-care`**: Short, scannable guide linked from *Seasonal Bouquets* and the footer—and printable as a **QR code on bouquet wraps**.
  - **`/delivery`** (or a dedicated `#delivery-zones` section on *Hours & Directions*): Plain list of neighborhoods/ZIPs, delivery days, order cutoff, and fees (confirm actual business terms). Link to it directly from *Seasonal Bouquets* and the footer. If delivery coverage is complex, put a tiny inline ZIP-check input directly on the page—no modal needed.
- **Footer:** Repeat the 4 main links alongside `Flower Care`, `Delivery Zones`, address, phone (`tel:`), and hours.

#### 2. Bouquet Gallery & Lightbox
- **Seasonal Bouquets page:** Clean responsive grid with real bouquet names, starting prices/sizes (if used), seasonal availability note, and descriptive `alt` text. If the catalog is small, skip filter bars and search entirely; only add simple category buttons (e.g., `All`, `Under $65`, `Sympathy`) if you have roughly 12+ items.
- **Optional lightbox** (when a visitor clicks a bouquet photo):
  - Visible **Previous / Next / Close** buttons and touch swipe on mobile.
  - Move focus into the dialog on open, trap focus while open, and **return focus to the clicked thumbnail** on close.
  - Standard keyboard support *only while the lightbox is focused*: `←` / `→` to step through photos and `Esc` to close. (Non-printable control keys, scoped focus—no `j`/`k`, no global listeners.)
  - Honor `prefers-reduced-motion`.

#### 3. Page Essentials
- **Home:** Clear statement of what you sell and where you are, primary CTA (`See Seasonal Bouquets`), secondary link (`Hours & Directions` or `Weddings`), and a compact delivery callout if you deliver.
- **Weddings:** Short, accessible inquiry form (name, email/phone, target date/month, venue/neighborhood, optional budget/guest count, notes), plain error messages, visible confirmation state with expected reply window—no global key listeners competing with inputs.
- **Hours & Directions:** Weekly hours (plus holiday-exception note if needed), clickable address opening Apple/Google Maps, `tel:` phone link, parking/pickup note, and delivery zones. Add `schema.org/Florist` structured data so local search and Maps surface hours and directions immediately.

#### 4. How to Actually Make It Feel "Fast Like a Modern Web App"
- Pre-rendered/static HTML with **near-zero JavaScript** on Home, Hours, Flower Care, and Delivery.
- Properly sized AVIF/WebP photography with explicit `width`/`height` attributes (zero layout shift), eager loading for the hero image, lazy loading below the fold.
- Link prefetching on hover/viewport (default in frameworks like Astro/Next) so moving between the 4 pages feels instant—without asking customers to learn key chords.
- No splash screens, gratuitous modals, or loading spinners.

---

### When to Revisit Search
Only add search if the site grows into a larger catalog (roughly 40–50+ arrangements, plants, gifts, and occasion pages) where browsing stops working. Even then, start with a **visible, labeled search box** on the shop page—not a `⌘K` badge hiding navigation.
