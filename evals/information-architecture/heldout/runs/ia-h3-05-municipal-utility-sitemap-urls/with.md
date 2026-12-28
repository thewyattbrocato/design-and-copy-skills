Below is a single recommended architecture for Cedar Valley Water & Power sized to a mid-size utility service site: primary navigation stays focused on high-frequency homeowner tasks, while commercial/developer and governance destinations move to structured footer hubs so they stay reachable without crowding the main bar.

*Note on assumptions:* Because no traffic logs, CMS export, or full page count were supplied, these placements reflect standard residential-first utility task priorities rather than validated click data. Verification steps for the borderline placements appear at the end.

---

## 1. Site Structure & Navigation Layers

Use **simple single-level dropdowns** (click- and keyboard-accessible, never cascading hover flyouts) on the six primary items. Each top-level label opens a real overview hub page and matches its page heading (`<h1>`) word for word. On inner pages, show a local sub-navigation containing only sibling pages in that canonical branch, plus location breadcrumbs tied to the single canonical path (omitted on the homepage and inside linear payment/application wizards, where a step indicator works better).

### Header Utility Layer (visually separate from primary nav)

High-frequency account, urgent, and cross-site actions live at the top right so homeowners never hunt inside menus during an outage or bill due date:

| Utility Item | Target | Role |
| --- | --- | --- |
| **Report Outage** | `/outages/report` | Urgent, high-contrast action link |
| **Pay Bill** | `/billing/pay` | Primary account action button |
| **Sign In** | Customer account portal | Account dashboard / autopay / usage |
| **Contact** | `/contact` | Emergency & billing phone numbers, hours |
| **Search** | Site search trigger | Lightweight lookup for guides, forms, and reports |

### Primary Navigation (6 homeowner-task sections)

Organized by visitor task and concrete object—never by internal department (`Electric` vs. `Water`) and free of catch-all buckets (`Resources`, `Services`, `Misc`). `Start & Stop Service` intentionally uses a verb phrase because plain clarity beats forcing strict noun parallelism.

| Top-Level Section (Hub) | Key Second-Level Pages | URL | Notes |
| --- | --- | --- | --- |
| **Billing** (`/billing`) | Pay a bill<br>Water leak adjustment<br>Payment assistance & plans<br>Understand your bill | `/billing/pay`<br>`/billing/leak-adjustment`<br>`/billing/assistance`<br>`/billing/bill-guide` | Covers bill payment bookmarks and replaces the legacy 2021 leak-adjustment PDF with a readable web page (printable form attached there). |
| **Rates** (`/rates`) | Electric rates<br>Water rates<br>Commercial rates<br>Fees & deposits | `/rates/electric`<br>`/rates/water`<br>`/rates/commercial`<br>`/rates/fees` | One canonical home for all rate schedules. Subsections use stable anchors (e.g., `/rates/electric#time-of-use`). |
| **Outages** (`/outages`) | Outage map<br>Report an outage<br>Restoration updates<br>Outage safety & prep | `/outages/map`<br>`/outages/report`<br>`/outages/updates`<br>`/outages/safety` | Supports bookmarked outage maps alongside urgent reporting and safety guidance. |
| **Start & Stop Service** (`/service`) | Start service<br>Stop service<br>Transfer service | `/service/start`<br>`/service/stop`<br>`/service/transfer` | Residential move-in/move-out flows; includes a subtle cross-link to commercial hookups for builders/businesses. |
| **Rebates** (`/rebates`) | Heat pump rebate<br>Thermostat & appliance rebates<br>Water-saving rebates<br>Rebate status & FAQs | `/rebates/heat-pumps`<br>`/rebates/appliances`<br>`/rebates/water-efficiency`<br>`/rebates/status` | Each rebate page keeps eligibility, payout rules, required documents, and application steps together in one place. |
| **Water Quality** (`/water-quality`) | Water quality reports<br>Water testing & safety<br>Conservation & watering | `/water-quality/reports`<br>`/water-quality/testing`<br>`/water-quality/conservation` | Features the latest annual report at the top (bookmark-safe) with archived years underneath. |

### Footer Structure (specialist, B2B, governance, and legal)

Demoting lower-frequency institutional and developer content keeps the primary bar calm while giving each group a clear home:

| Footer Group | Links | Canonical URLs |
| --- | --- | --- |
| **Business & Builders** | Hub overview<br>Commercial hookups<br>Commercial rates *(cross-link)* | `/business`<br>`/business/commercial-hookups`<br>`/rates/commercial` |
| **Governance** | Hub overview<br>Board agendas<br>Board minutes<br>Public notices<br>Board members | `/governance`<br>`/governance/board-agendas`<br>`/governance/board-minutes`<br>`/governance/public-notices`<br>`/governance/board-members` |
| **About** | About Cedar Valley Water & Power<br>Contact & office hours<br>Service area<br>News & alerts<br>Careers | `/about`<br>`/contact`<br>`/about/service-area`<br>`/about/news`<br>`/about/careers` |
| **Policies & Access** | Privacy policy<br>Terms of use<br>Accessibility<br>Language assistance | `/policies/privacy`<br>`/policies/terms`<br>`/policies/accessibility`<br>`/policies/language-assistance` |

---

## 2. URL & Permalink Scheme

Use predictable, human-readable paths that survive future org-chart changes and match the canonical breadcrumb path:

- **Format rules:** Lowercase ASCII only; hyphens (`-`), never underscores; no file extensions (`.aspx`, `.html`, `.php`) on web pages; no internal department prefixes (`/elec/`, `/water/`) or CMS version folders (`/2021_final_v3/`).
- **Consistent normalization:** Standardize on **no trailing slash** (except root `/`) and enforce lowercase via server-level `301` redirects.
- **Breadcrumb alignment:** Keep URL segments aligned 1:1 with location breadcrumbs (e.g., `/billing/leak-adjustment` → `Home / Billing / Water Leak Adjustment`). The one intentional shortening is `/service` for `Start & Stop Service` to avoid clunky repetition like `/start-stop-service/start-service`.
- **HTML first for forms & guides:** Publish procedures like water leak adjustments as regular HTML pages (`/billing/leak-adjustment`), linking any downloadable PDF forms from that page at clean, version-free filenames (e.g., `/billing/leak-adjustment/request-form.pdf`). That way, updated forms never force URL changes or orphan bookmarked PDFs.
- **Dated & recurring records:**
  - *Evergreen landing page:* `/water-quality/reports` always displays the current report first and lists past years below. Bookmarks to this URL stay current automatically every year.
  - *Chronological archives (the only 3rd-level exception):* Use year slugs where date is the natural lookup cue—`/water-quality/reports/<year>` and `/governance/board-agendas/<year>`. Keep meeting packet filenames readable (e.g., `/governance/board-agendas/2026/2026-04-14-agenda.pdf`).
- **Transient state in query parameters:** If interactive sub-tools (like the outage map or an agenda archive filter) support filters, map bounds, or sort order, store them in query parameters (e.g., `/outages/map?area=north`) rather than minting duplicate path URLs.
- **Echoing legacy terms:** Where printed bills or older guides still use legacy phrasing (such as "Consumer Confidence Report / CCR" or "Leak Credit Form"), include that term naturally inside the opening sentence of the canonical page so visitors immediately confirm they landed in the right place.

---

## 3. Handling Cross-Cutting Topics Without Duplicating Pages

Assign **every piece of content one canonical parent, one URL, and one breadcrumb trail**. Connect intersecting journeys with contextual deep-links—never copied pages or competing trees.

### Walkthrough: Heat-Pump Rebate + Electric Time-of-Use Rates

1. **Canonical homes:**
   - Heat-pump rebate lives solely at `/rebates/heat-pumps` (`Home / Rebates / Heat Pump Rebate`).
   - Electric rates (including Time-of-Use) live solely at `/rates/electric` (`Home / Rates / Electric Rates`), with the TOU table and peak-hour rules anchored at `#time-of-use`.
2. **Deep-link straight to the relevant subsection:** On `/rebates/heat-pumps`, surface key prerequisites and cost-decision steps directly beside the application call-to-action—including a direct contextual link to `/rates/electric#time-of-use` (*"Check electric time-of-use rates to compare peak vs. off-peak running costs before you apply"*). Summarize *why* it matters in one or two sentences; never copy the rate table onto the rebate page.
3. **Separate local links from cross-links:** Keep sibling pages (`Heat pump rebate`, `Thermostat & appliance rebates`, `Water-saving rebates`) in the section's local navigation, and place cross-section links inside a visually separate **"Related rates & tools"** callout or inline step list.
4. **Link back from the destination:** Under `#time-of-use` on `/rates/electric`, include a matching contextual link back to `/rebates/heat-pumps` (*"Installing a heat pump? Check rebate eligibility and application steps"*).
5. **Preserve stable wayfinding:** When a homeowner jumps from `/rebates/heat-pumps` to `/rates/electric#time-of-use`, the active nav shifts to `Rates` and the breadcrumb reads `Home / Rates / Electric Rates`—never a fake path like `Home / Rebates / Electric Rates`. Bookmarks and shared links always reflect the true home.

### Other Cross-Cutting Links Using the Same Pattern

| Journey Crossing Sections | Canonical Page(s) | Cross-Link Pattern |
| --- | --- | --- |
| Commercial builder checks hookups & rates | `/business/commercial-hookups` & `/rates/commercial` | `/business/commercial-hookups` links directly to `/rates/commercial` instead of duplicating commercial rate tables inside `/business`. |
| Developer lands on residential start service | `/service/start` & `/business/commercial-hookups` | Residential `/service/start` includes a brief note linking to `/business/commercial-hookups`. |
| Homeowner with a spike on their bill | `/billing/bill-guide` & `/billing/leak-adjustment` | Bill guide links straight to `/billing/leak-adjustment` (and back to `/water-quality/conservation` for ongoing water-use checks). |
| Billing mailer points to annual water report | `/billing` & `/water-quality/reports` | Links to canonical `/water-quality/reports` rather than summarizing lab tables on billing pages. |

---

## 4. Redirect & Alias Strategy for Migration

Protect existing bookmarks, search rankings, and printed bill URLs with a disciplined, 1-to-1 migration map:

1. **Single-hop `301` permanent redirects—no chains, no homepage dumps:** Map every live legacy URL individually to its closest equivalent canonical page. Collapse any prior chains (`A → B → C` becomes `A → C` directly). Only return a tailored `404` or `410 Gone` (with site search and top homeowner links) for truly retired items with no live equivalent (such as expired one-time event flyers).
2. **Match query-parameter CMS URLs explicitly:** Legacy routes like `/portal.aspx?dept=elec&cat=42&id=918` cannot be handled by path-only rules. Configure edge or server redirect rules that parse query parameters regardless of order (so `?cat=42&dept=elec&id=918` matches too) and strip the query string on the `301` target. Pull the real target ID table from the legacy CMS export before launch—for example:

| Legacy URL / Pattern | Rule Type | Target | Note |
| --- | --- | --- | --- |
| `/portal.aspx?dept=elec&cat=42&id=918` | `301` (query-param match) | Exact matched canonical page (e.g., `/rates/electric#time-of-use` or `/rebates/heat-pumps`) | Verify actual `id=918` record in the CMS export before mapping—do not guess. |
| Unrecognized `/portal.aspx?...` | Helpful `404` (logged) | Custom error page with search & top links | Avoids silently dumping broken bookmarks on the homepage and surfaces gaps in logs. |
| `/docs/2021_final_v3/water_leak_adj.pdf` | `301` | `/billing/leak-adjustment` | Sends visitors to current HTML eligibility rules and the latest downloadable form—not a stale 2021 PDF. |
| Historical archived PDFs (e.g., prior-year reports/agendas) | `301` | `/water-quality/reports/<year>` or `/governance/board-agendas/<year>/...` | Preserves public-record citations at clean archive URLs. |

3. **Keep printed-bill redirects active indefinitely:** Printed bills, refrigerator magnets, welcome packets, and mailers cannot be recalled or edited. Never retire redirects for URLs that appeared in print.
4. **Add short, evergreen aliases for future printed materials:** Going forward, print stable short links on bills and inserts that survive future redesigns—each resolving cleanly in a single hop to one canonical destination:
   - `/pay` → `301` to `/billing/pay`
   - `/outage-map` → `301` to `/outages/map`
   - `/water-report` (and `/ccr`, if previously printed) → `301` to `/water-quality/reports`
   - *Rolling annual files note:* Point print aliases to `/water-quality/reports` (permanent `301`) rather than a year-stamped PDF. If a direct shortcut to *this year's* PDF file is ever required, use a **`302` temporary redirect** so browsers do not cache last year's PDF when the new report publishes.
5. **Preserve fragment targets & cutover hygiene:** Include hash anchors explicitly when mapping legacy links to subsections (e.g., `#time-of-use`). Update all internal navigation links, XML sitemaps, and canonical URL tags at launch so internal clicks never traverse a redirect. Before launch, validate the map against real inputs: legacy CMS export, server access logs, search-console top landing pages, printed bill/mailer templates, and customer-service email macros. Post-launch, watch `404` logs, top referrers, and support calls to catch unmapped legacy bookmarks quickly.

---

## Ambiguities & Lightweight Check Before Launch

Three genuine grouping calls deserve confirmation against real user behavior rather than guesswork:

- **Water leak adjustment:** Homeowners may look under **Billing** (because they want a bill credit) or **Water Quality** (because it involves water/pipe leaks).
- **Commercial hookups:** Builders may look inside **Start & Stop Service** instead of scrolling to the footer **Business & Builders** hub (mitigated by the cross-link on `/service/start`).
- **Rate schedules:** Some visitors expect **Rates** to sit inside **Billing** rather than stand beside it as a top-level item.

**Smallest check:** Start by auditing existing logs (top internal searches, zero-result queries, top exit/landing pages, and customer-service call topics). If doubts remain, run a quick **card sort** to test conceptual grouping (without naming contested items as closed-sort bucket labels) and a **tree test** using neutral tasks—such as *"After fixing a burst pipe, where would you apply for a credit on a high water bill?"* and *"You are installing a heat pump and want to compare peak vs. off-peak electric rates before applying for a rebate"*—comparing success rates and first-click confidence between competing placements before finalizing.
