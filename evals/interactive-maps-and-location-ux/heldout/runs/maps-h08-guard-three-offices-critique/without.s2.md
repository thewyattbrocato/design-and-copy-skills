**No — reject this proposal.** Do not replace your three-card address list with a full-bleed interactive map locator.

Your agency is proposing a **discovery tool** designed for a 200-location retail chain to solve a **retrieval task** for three known offices in one city. Every feature they pitched adds clicks, visual noise, maintenance cost, and failure modes between clients and the four things they actually came to do: copy a phone number, check hours, read the parking-garage note, and tap an address for directions.

---

### Critique of the Proposal

#### Findings by Severity

| Feature / Decision | Severity | Why It Hurts Marigold's Clients |
| --- | --- | --- |
| **Full-bleed map + synchronized split-pane drawer** | **Critical** | Inverts the page's job. Three offices fit on a single screen simultaneously as plain text; putting a map first forces phone numbers, hours, and parking notes behind clicks, drawers, or collapsed cards. On mobile (where clients actually tap for directions), split-pane maps turn into cramped bottom sheets and cause scroll-hijacking (panning the map fights scrolling the page). Text inside interactive overlays is also harder to highlight and copy. |
| **Automatic geolocation prompt on page load** | **Critical** | Asks for a sensitive browser permission before the visitor has shown any intent. Most users reflexively click **Block**, which permanently suppresses future prompts if they ever want location. For an accounting firm serving privacy-conscious tax clients, an unsolicited location popup also damages trust — and solves nothing when naming the three neighborhoods takes one second to read. |
| **Marker clustering** | **High** | Solves pin overlap for dozens or hundreds of locations. With three offices in one city, clustering either never fires (dead code/bloat) or groups your three clear options into a single mystery circle labeled `3` at default zoom, hiding the choices behind an extra zoom-and-tap step. |
| **Radius slider** | **High** | A filter built for sparse-to-dense searching makes no sense over three fixed items. Sliding it either shows all three offices or arbitrarily hides one or two, creating artificial dead ends ("No offices found") for someone who simply wanted Westgate's phone number. Range sliders are also awkward on touchscreens and via keyboard compared to scanning three cards side by side. |
| **"Search this area" button** | **High** | Borrowed from marketplace maps (hotels, real estate) that cannot load thousands of pins at once. Three office records are a few hundred bytes of static data. Requiring a manual re-query after panning introduces stale results and confusion ("Did I need to press that just to see Northbrook?"). |
| **Map SDK weight, cost, and accessibility** | **Medium–High** | Live map libraries ship heavy JS bundles, bill per map load/API call, require ongoing key maintenance, and degrade slowly when a client has weak reception pulling into a concrete parking garage. Canvas/SVG maps, range sliders, and dynamic drawers are also hard to make keyboard- and screen-reader-accessible compared to semantic HTML — a real risk for an accounting firm with older or assistive-tech clients. |
| **Crawlability & printability** | **Medium** | Hiding hours, phone numbers, and parking notes inside JS-hydrated drawers or map popups makes local SEO extraction, browser auto-detection, and printing appointment details less reliable than plain DOM text. |

#### Scorecard (Proposal vs. Job to Be Done)

*Scale: 1 = actively obstructs the task · 3 = workable with friction · 5 = fits the task cleanly*

| Criterion | Score | Anchor |
| --- | :---: | --- |
| Task speed (4 core actions) | **1 / 5** | All 4 tasks move from instant scan to click/dismiss/hunt. |
| Mobile ergonomics | **1 / 5** | Split-pane drawers and pan-vs-scroll conflict break on phones. |
| Scope & complexity fit | **1 / 5** | Built for multi-region discovery; you have 3 static offices. |
| Trust & privacy | **2 / 5** | Page-load geolocation prompt feels intrusive for a tax firm. |
| Accessibility | **2 / 5** | Sliders, map pins, and synced drawers regress keyboard/screen-reader use. |
| Performance & upkeep | **2 / 5** | SDK bloat, tile/API fees, and poor weak-signal garage loading. |

#### What's Worth Keeping from the Idea

- **Spatial orientation** — a *secondary* view showing roughly where Downtown, Northbrook, and Westgate sit relative to each other can genuinely help first-time visitors choose an office.
- **One-tap mobile directions** — making route launch obvious and effortless is the right instinct.
- **Visual polish** — if the agency noticed inconsistent spacing, weak typography, or outdated cards in your current three-card list, fix the cards rather than replacing the pattern.

---

### What to Ship Instead

Keep and upgrade the **three-card address list** as the entire primary experience. No clustering, no radius slider, no "Search this area" button, no automatic geolocation prompt, and no split-pane drawer.

#### 1. Upgraded Three-Card Layout (Primary Experience)
- **Desktop:** Three equal columns side by side above the fold so clients can compare all three offices at a glance with zero interaction.
- **Mobile:** Single vertical stack with generous spacing and no nested scrolling.
- **Optional jump links at the top (mobile only):** Compact anchor pills (`Downtown` · `Northbrook` · `Westgate`) so a client on a phone can skip straight to the third card in one tap.

#### 2. Anatomy of Each Card (Ordered by Your Four Tasks)
1. **Office name + one-line landmark cue:** e.g., *Downtown — Near Main & 4th* (gives instant orientation without needing a map).
2. **Phone number (two effortless paths):** Plain selectable text wrapped in a `tel:` link for one-tap calling on mobile, paired with a small **Copy** button next to it that shows an inline, screen-reader-announced confirmation (`Copied`).
3. **Hours:** Clean two-column table/list (`Mon–Fri`, `Sat`, etc.) with `tabular-nums` alignment, plus a clear note if tax-season hours differ. No hover tooltips or collapsed accordions.
4. **Parking-garage note (always visible on the card face):** Treat this as first-class copy, not fine print — garage entrance street, validation instructions, floor/elevator note, or drop-off guidance. Clients read this while arriving and stressed; never hide it behind an info icon.
5. **Address + Directions action:** Full selectable street address with suite number, a clear **Get Directions** link (linking directly to each office's verified map-listing URL — optionally offering an unobtrusive Google Maps / Apple Maps link pair if your client base is split on iOS and desktop), and an optional subtle **Copy address** button.
6. **Secondary items (quietly below the fold of each card):** Office-specific email, fax, or "Book a meeting" link, visually subordinate so they don't compete with the four main tasks.

#### 3. Where the Map Goes (Pick One)
- **Recommended — Static overview image below the cards:** One lightweight, high-DPI static map image (SVG or compressed PNG/WebP) showing the city with three clearly labeled pins (`Downtown`, `Northbrook`, `Westgate`) and major cross-streets or highways. Wrap each pin or caption in a direct directions link. Zero JS SDK, zero API billing, zero scroll-hijacking, instant load even in an underground garage.
- **Alternative — On-demand interactive map below the cards:** Only if stakeholders strongly want zoom/pan. Render a static preview image with a **Load interactive map** button, or a simple lazy-loaded embed showing the three fixed pins. Still no clustering, slider, search button, drawer, or geolocation.

#### 4. High-ROI Polish (Far Better Use of Agency Budget)
- **Semantic HTML + structured data:** Use `<address>`, clean hours markup, and `AccountingService` / `LocalBusiness` JSON-LD for each of the three offices with consistent Name, Address, and Phone so Google, Apple Maps, and mobile browsers parse them cleanly.
- **Tap targets & contrast:** Minimum 44×44 px targets on phone/directions/copy buttons, strong text contrast, and readable body sizing.
- **Print stylesheet:** Tax clients regularly print location pages before appointments — a clean three-card page prints effortlessly on one sheet; an interactive map locator prints as a broken box.
- **Tiny payload for weak signal:** Plain HTML/CSS ensures the parking-garage note loads reliably even inside a concrete garage.

---

### Suggested Build Order & Re-scoping Note

1. **Must ship (P0):** Upgraded three-card layout with visible phone + copy button, hours, always-visible parking-garage note, copyable address, and direct directions links — plus mobile anchor pills.
2. **Should ship (P1):** Static three-pin city overview map below the cards, `LocalBusiness` JSON-LD schema for all three offices, and a clean print stylesheet.
3. **Nice to have (P2):** Subtle "Tax-season hours" banner toggle for the firm's CMS and verified Apple Maps + Google Maps link pair if clients request both.

**What to tell the agency:** *"Please pause the map-locator scope and re-quote an upgraded three-card Contact & Locations page with a static three-pin overview map below the cards, one-tap copy/call/directions actions, always-visible parking notes, structured local-business schema, and print styling. It will ship faster, load reliably on phones, cost less to maintain, and match how our clients actually use the page."*

**When to revisit a locator UI:** Only if Marigold grows to roughly 15–20+ offices across multiple metro areas where scanning a list stops working — and even then, start with a simple search input and neighborhood filter before introducing clustering or sliders.
