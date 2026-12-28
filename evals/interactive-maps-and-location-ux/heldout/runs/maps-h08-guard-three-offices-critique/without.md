**Verdict: No — reject the proposal.**

Every feature your agency pitched solves a *discovery problem for dozens or hundreds of unknown locations across a large region* (think a national retailer or pharmacy chain). Marigold has **three known offices in one city**. Your visitors are not browsing a database to discover whether a branch exists within 15 miles—they already have an office in mind and want to **copy a phone number, check hours, read the parking note, or launch directions** in seconds.

Replacing a scannable three-card list with a map-first locator adds visual weight, mobile friction, accessibility regressions, and ongoing maintenance cost while making every single one of those four tasks slower.

---

### Feature-by-feature critique

| Severity | Proposed feature | Why it fails with 3 offices in 1 city | Impact on Marigold's 4 core tasks |
| :--- | :--- | :--- | :--- |
| **Critical** | **Full-bleed interactive map replacing the card list** | Maps answer *"roughly where in the city are these?"*—a secondary question for most repeat clients. Full-bleed maps also create mobile scroll traps (pan gestures hijack vertical scrolling), load heavy third-party JS/tiles, break clean text selection inside popups, and introduce API billing/key/uptime dependencies. | Pushes phone numbers, hours, parking notes, and directions behind pins and popups instead of putting them at eye level. Screen-reader and keyboard navigation are much worse than semantic HTML cards. |
| **Critical** | **Automatic geolocation prompt on page load** | Asking for location before the user clicks anything triggers reflexive denial—and once denied in a browser, the permission is sticky. Desktop IP geolocation is also routinely inaccurate (wrong side of town or wrong city). For a tax and advisory firm, an unsolicited permission dialog erodes trust. | Interrupts the page load before the client can read a number or hours, with zero benefit when all three offices already fit in one glance. |
| **High** | **Synchronized split-pane drawer** | Forces click/tap-to-reveal for information that fits comfortably side by side. Splits focus, introduces nested-scroll headaches on phones and short laptops, and requires careful focus management and state-sync logic that can break or drift. | Makes comparing hours across Downtown, Northbrook, and Westgate—or grabbing a parking note on the walk from a garage—require unnecessary extra taps. |
| **High** | **Marker clustering** | Clustering prevents dozens of overlapping pins from turning into an unreadable blob. With three offices in one city, it either **never activates** (dead code and extra library weight) or **collapses your three offices into a "3" circle when zoomed out**, adding a click just to see pins that fit easily on screen. | Adds zero clarity and actively hides offices at wider zoom levels. |
| **Medium** | **Radius slider** | Nobody shops for an established three-office accounting firm by dragging a distance slider between 2 and 12 miles. Its main effect here is creating dead ends (*"0 locations found—expand your radius"*) or hiding the exact office whose hours or parking note someone needed to check. | Creates false precision and unnecessary empty states for a fixed list of three items. |
| **Medium** | **"Search this area" button** | Built for paginated server queries over large location inventories. With three static addresses, panning slightly off-center hides every office, and panning back re-queries data the page already has. | Dead affordance that clutters the interface and invites confusion when results disappear. |

**Cross-cutting concern — ongoing cost & scope fit:** This proposal reads like a stock enterprise store-locator template applied to a three-office firm. You would pay up front for bespoke map state management and keep paying over time for map vendor keys/billing, SDK updates, and cross-device bug fixes—all to degrade usability on your simplest, highest-intent page.

---

### What to ship instead

Build a **card-first, zero-click-to-read** page, with a lightweight orientation map *below* the cards as a supporting visual.

#### 1. Primary UI: Upgraded three-card list (above the fold)
Keep **Downtown**, **Northbrook**, and **Westgate** as semantic HTML cards in a responsive grid (`3` columns on desktop, `1` column on mobile) with identical field order so clients can scan straight across or down:

- **Mobile quick-jump strip (optional, mobile only):** Three compact anchor links at the top (`Downtown` · `Northbrook` · `Westgate`) so a Westgate visitor on a phone doesn't have to scroll past two full cards.
- **Office name + short landmark cue:** e.g., cross-street or building name for instant recognition.
- **Phone number (works on both desktop and mobile):** Wrap in a `tel:` link for one-tap calling on phones **plus** provide an adjacent **Copy** button (with brief `"Copied"` feedback announced via an accessible live region) so desktop users can copy the number without launching a calling app.
- **Hours:** Full standard hours directly visible—no hover tooltips, no hidden tabs. Add a clear seasonal note during tax season (or holiday closures) rather than relying on a fragile live `"Open now"` badge unless timezone and holiday overrides are maintained.
- **Parking-garage note (always visible):** Treat this as first-class text right on the card—entrance street, gate/height info, validation policy, and how to reach the lobby. Never bury it behind an `"i"` icon or drawer.
- **Address + Directions action:** Selectable street address (plain text, easy to copy) paired with a clear **"Get directions"** link that opens the visitor's maps app via a standard HTTPS directions link (e.g., Google Maps universal URL; optionally offer Apple Maps alongside if your audience skews heavily iOS).
  - *Practical catch:* If any parking-garage entrance differs from the mailing address, point the directions coordinates at the **garage entrance** (or label a second link `"Directions to parking garage"`).

#### 2. Supporting visual: Static city map *below* the cards
For clients who genuinely want to see where Downtown, Northbrook, and Westgate sit relative to each other:

- **Recommended default:** One **static map image** (self-hosted branded SVG or pre-rendered static tile image with required attribution) showing all three clearly labeled pins across the city, with crisp alt text and matching captions below. It loads instantaneously, never hijacks scrolling, works cleanly offline or on spotty cellular in a garage, and has zero recurring JS/API maintenance.
- **Only if clients truly need pan/zoom:** Place a **single click-to-load interactive map below the cards**, pre-fitted to show all three pins at once—**no** clustering, **no** radius slider, **no** `"Search this area"`, **no** auto-geolocation, and **no** split-pane drawer. Use cooperative gesture handling (`Ctrl`/two-finger zoom) so scrolling past it never gets trapped, and make pin popups show only the office name, one-line parking hint, and a Directions link.
- **Skip geolocation unless requested:** If you later find visitors genuinely don't know which branch is closest, add a subtle, **user-initiated** `"Highlight nearest office"` button that requests location *only on click*, subtly marks the nearest card with approximate distance, and falls back gracefully if denied—never hiding the other two cards.

---

### What to keep & how to redirect the agency

- **Keep:** The three-card architecture as the primary source of truth.
- **Redirect the budget** toward improvements that actually help Marigold's clients: clean typography and mobile spacing, one-tap copy + `tel:` buttons, verified garage-entrance directions links, tax-season/holiday hours formatting, and clear contact/appointment next steps (e.g., secure client-portal link or inquiry form).
- **Acceptance checks before sign-off:**
  1. On both a phone and a laptop, a visitor can read all three phone numbers, hours, and parking notes **without clicking anything**.
  2. Copying a phone number or address works cleanly on desktop, and tapping `tel:` / `"Get directions"` works natively on iOS and Android.
  3. Zero permission prompts fire on page load, and scrolling past the map never traps touch or wheel input.
  4. Every card is readable by keyboard and screen reader using standard semantic HTML (`<address>`, clear headings, real links/buttons, announced copy confirmation, and map alt text).
