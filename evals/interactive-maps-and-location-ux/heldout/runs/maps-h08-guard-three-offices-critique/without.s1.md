**Short answer: No — do not approve this proposal.**

Your agency is proposing a pattern built for multi-region franchises with dozens or hundreds of locations. With **three fixed offices in one city**, every proposed feature adds clicks, friction, failure modes, and ongoing cost while making all four real client tasks slower and harder—especially on mobile.

---

### Critique of the Proposed Locator

| Proposed Element | Severity | Why It Hurts Marigold's Clients |
| --- | --- | --- |
| **Replacing the 3-card list with a full-bleed map** | **Blocker** | Hides the exact information clients came for (phone, hours, parking, address) behind pin taps and drawers. Turns a 3-second glance into an interactive scavenger hunt. |
| **Automatic geolocation prompt on page load** | **Critical** | Fires a browser permission popup before clients have context or intent. Feels intrusive for a firm built on trust; reflexive denials are sticky in browsers; and it does nothing for a client calling Westgate or checking Downtown parking from home. |
| **Marker clustering** | **Critical** | Clustering exists to de-clutter overlapping sets of 20–500+ pins. With three offices in one city, it collapses distinct neighborhoods into a numbered bubble (e.g., `2` or `3`) at normal zoom levels—actively hiding Downtown, Northbrook, and Westgate until the user zooms or taps. |
| **Radius slider** | **High** | Asks clients to guess distances in miles instead of picking a familiar neighborhood name they already recognize. Introduces useless empty states (*"0 locations found"*) for a list that fits on one screen. Depends on geolocation or typed addresses to function. |
| **"Search this area" button** | **High** | Implies an open-ended directory beyond the viewport. Panning slightly off-center and tapping it yields zero results, making clients wonder if the site is broken or an office closed. |
| **Synchronized split-pane drawer** | **High** | On desktop, map panning can silently hide offices from the list and break predictable tab/reading order. On mobile, split panes collapse into cramped sheets that trap scroll gestures, make selecting/copying text fiddly, and shrink parking notes. |
| **Hidden cost, speed & accessibility drag** | **Medium–High** | Heavy map SDK bundles and tile requests slow cellular load times right when a client is outside a parking garage looking up directions. Adds API key management, potential vendor billing, fragile third-party outages, harder keyboard/screen-reader accessibility, and weaker plain-HTML NAP (Name, Address, Phone) clarity for local search. |

---

### What to Keep

* **The always-visible three-card structure** as the primary, top-of-page experience.
* **The instinct to offer geographic orientation**—just demote it from the primary UI to a lightweight, secondary visual below the cards.
* **Native phone navigation**—send clients straight to their phone's map app instead of rebuilding a weaker map inside your website.

---

### What to Ship Instead

Keep the page fast, semantic, and completely static-HTML-first so every task succeeds in **one tap or glance with zero popups**.

#### 1. Primary layout: Three equal, always-visible office cards
* **Desktop:** 3-column side-by-side grid (`Downtown`, `Northbrook`, `Westgate`) so clients can compare hours and locations at a glance.
* **Mobile:** Stacked vertical cards with full details open—no accordions, tabs, carousels, or drawers.

#### 2. Consistent card anatomy (built around your 4 tasks)
1. **Office name** (`<h2>`), optionally paired with a short orientation cue (e.g., cross-street or district).
2. **Phone number** as a tappable `tel:` link (mobile) **plus a compact "Copy" button** (desktop/mobile) with brief inline confirmation (*"Copied"* announced via `aria-live="polite"`).
3. **Hours** in a compact, aligned day/time layout. Explicitly separate standard hours from tax-season hours if they differ—avoid fragile automated *"Open now"* badges unless holiday exceptions are actively maintained.
4. **Parking-garage note** displayed directly as plain, scannable text—never tucked behind a hover tooltip, `?` icon, or toggle. Include the entrance street, validation/cost note, and suite/elevator tip if relevant.
5. **Street address & directions action**: Render the full address (with suite) in semantic `<address>` markup, paired with a prominent **"Get directions"** link pointing to a standard maps URL (and an optional small "Copy address" action if clients paste addresses into rideshare apps). Use generous mobile tap targets (at least 44×44 px).

#### 3. Secondary geographic context (optional, *below* the cards)
* Add a **single lightweight static map image** showing all three labeled pins (`Downtown`, `Northbrook`, `Westgate`) at once, with descriptive `alt` text and no clustering, sliders, or scroll traps. (If stakeholders insist on an interactive embed, keep it bounded in height below the cards, lazy-loaded or click-to-load, with zoom-on-scroll disabled.)
* Optional high-value alternative to spend that agency budget on: a **clean thumbnail photo of each building/parking-garage entrance** inside its card. For clients actually trying to park, that beats an interactive pin every time.

#### 4. Technical hygiene
* Semantic HTML + structured data (`AccountingService` / `LocalBusiness` JSON-LD for each office) for consistent search indexing.
* Zero blocking map JavaScript on initial page load.
* Strong text contrast, clear focus states, and logical keyboard order across cards.

---

### Suggested Implementation Order & Agency Redirect

1. **Refine the three cards** with `tel:` + Copy phone button, scannable hours (noting any tax-season shifts), always-visible parking notes, and reliable native directions links.
2. **Verify mobile usability & accessibility**: tap-target sizes, text selection/copying, contrast, focus order, and structured data.
3. **Add the optional static 3-pin overview map** *below* the cards (and optional entrance/garage photos if helpful).
4. **Run a quick phone test**: on cellular, can someone copy a number, read the garage note, or open directions in under 5 seconds with zero popups or zooming?

**When to revisit a map locator:** only if Marigold expands to roughly 15–20+ offices across multiple cities or metro areas where clients no longer recognize office names by sight.

If you'd like, I can also draft a concise reply you can send straight to the agency declining the locator and redirecting the scope.
