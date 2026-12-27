This design treats Cedar Valley Water & Power as a mid-size service utility serving primarily residential homeowners, with smaller commercial/builder and civic-governance audiences. It commits to one shallow, customer-domain hierarchy (no department org-chart splits like `Electric` vs. `Water`, no catch-all `Resources` or `Misc` folders), lightweight forgiving search, and structured filters only inside list/archive views (such as board agendas, past rate schedules, and the outage map).

---

## 1. Site Structure & Navigation Layers

### Header — Utility Strip (right-aligned, separate from the primary bar)
Keep utility controls focused on recurring account/support actions so they never crowd topic navigation:
- **Pay bill** (single prominent action button → `/billing/pay`, same canonical URL as under Billing)
- **Sign in** → `/account`
- **Contact** → `/contact`
- **Search** → `/search?q=...` (indexes titles, headings, plain-language synonyms, and legacy printed phrases such as "CCR" or "leak credit")

### Header — Primary Navigation (6 top-level sections, 1–2 levels deep)
All six labels use concrete, everyday customer-service nouns on one axis, ordered by urgency and everyday task frequency (validate ordering against real server and call-center logs). Each top-level label opens a real hub page on click and optionally previews its children in a single-level dropdown (click and keyboard accessible; no cascading flyouts).

| Top-level section | Canonical hub URL | Key second-level pages |
| --- | --- | --- |
| **Billing** | `/billing` | • Pay a bill (`/billing/pay`) *(bookmarked)*<br>• Payment plans & autopay (`/billing/payment-options`)<br>• Understand your bill (`/billing/bill-guide`)<br>• Water leak adjustment (`/billing/water-leak-adjustment`)<br>• Financial assistance (`/billing/assistance`) |
| **Outages** | `/outages` | • Outage map (`/outages/map`) *(bookmarked; live interactive tool)*<br>• Report an outage (`/outages/report`)<br>• Outage alerts & updates (`/outages/alerts`)<br>• Planned outages & safety (`/outages/safety`) |
| **Service** | `/service` | • Start service (`/service/start`)<br>• Stop service (`/service/stop`)<br>• Transfer service (`/service/transfer`)<br>• Meters & connections (`/service/meters`) |
| **Rates** | `/rates` | • Electric rates (`/rates/electric` — sections `#residential`, `#time-of-use`, `#commercial`)<br>• Water rates (`/rates/water` — sections `#residential`, `#commercial`)<br>• Fees & deposits (`/rates/fees`)<br>• Past rate schedules (`/rates/archive`) |
| **Water quality** | `/water-quality` | • Water quality reports (`/water-quality/reports`) *(bookmarked; newest report inline + archive)*<br>• Alerts & advisories (`/water-quality/alerts`)<br>• Testing & water sources (`/water-quality/testing`) |
| **Rebates** | `/rebates` | • Heat pumps (`/rebates/heat-pumps`)<br>• Appliances & weatherization (`/rebates/efficiency`)<br>• Water-saving rebates (`/rebates/water-saving`)<br>• Check application status (`/rebates/status`) |

*Flattening note:* Water leak adjustment sits directly at `/billing/water-leak-adjustment` rather than inside an extra `/billing/adjustments/` folder that would only wrap one item. Similarly, electric time-of-use rates live as a deep-linkable section (`#time-of-use`) on `/rates/electric` so visitors can compare schedules side by side at two levels deep (promote to `/rates/electric/time-of-use` only if enrollment guides, seasonal hour tables, and FAQs later make the combined page unwieldy).

### Footer (4 grouped columns — demotes specialist, B2B, governance, and legal links)
Commercial hookups, board governance, and institutional records stay reachable on every page without crowding the residential main menu:

| Business & builders | About & governance | Emergency & contact | Policies & legal |
| --- | --- | --- | --- |
| Business & builders hub (`/commercial`) | About Cedar Valley (`/about`) | Contact & office hours (`/contact`) | Privacy policy (`/policies/privacy`) |
| Commercial hookups (`/commercial/hookups`) | Board agendas (`/about/board-agendas`) | 24/7 outage & water-emergency phone *(plain text / tel link)* | Terms of service (`/policies/terms`) |
| Contractor specifications (`/commercial/specifications`) | Budgets & public records (`/about/public-records`) | Customer service office address *(plain text)* | Accessibility (`/policies/accessibility`) |
| | Careers (`/about/careers`) | News & public notices (`/news`) | Rate schedules & tariffs *(link to `/rates`)* |
| | Bids & procurement (`/about/procurement`) | | |

### Wayfinding & Local Navigation
- Highlight the active section and page in both the primary bar and the section's local left sidebar. Visually separate local sibling links from cross-links to other sections.
- Use **location breadcrumbs** tied 1:1 to the canonical URL path on all second-level and archive pages (for example, `Home / Rebates / Heat pumps`, `Home / Billing / Water leak adjustment`, `Home / About / Board agendas`). Omit breadcrumbs on the homepage.
- Match each destination page's main heading to its nav link label (and echo familiar legacy terms naturally in the intro, e.g., noting "Consumer Confidence Report (CCR)" on `/water-quality/reports`).
- Keep internal search return links (`← Back to search results`) separate from breadcrumbs and session-only, so they disappear cleanly on bookmarks and shared links.

---

## 2. Human-Readable URL & Permalink Scheme

Enforce five structural conventions site-wide:
1. **Lowercase ASCII and hyphens only** (`/water-leak-adjustment`, never `water_leak_adj` or spaces).
2. **One trailing-slash rule** (no trailing slash, e.g., `/billing/pay`), normalized alongside lowercase and HTTP-to-HTTPS.
3. **No CMS artifacts, extensions, department prefixes, or file-version tags** — drop `.aspx`, `.html`, `?dept=elec&cat=42&id=918`, and `2021_final_v3`.
4. **HTML-first canonical pages for policies and forms** — downloadable PDFs are secondary printable attachments served from unversioned paths so updates overwrite cleanly instead of minting `_v3` URLs.
5. **Query parameters for filter, sort, and pagination state** — never create duplicate path directories for filtered combinations.

| Content type | URL pattern | Example | Stability rule |
| --- | --- | --- | --- |
| Core section / service page | `/<section>` or `/<section>/<page>` | `/billing/water-leak-adjustment` | Stable across internal reorgs; no team names in paths |
| Subsection / schedule anchor | `/<section>/<page>#<subsection>` | `/rates/electric#time-of-use` | Deep-linkable without duplicating the page |
| Recurring report (evergreen bookmark target) | `/water-quality/reports` | `/water-quality/reports` | Always renders the newest published annual report inline plus an archive list below |
| Historical annual report | `/water-quality/reports/<YYYY>` | `/water-quality/reports/2026` | Immutable permalink for citations and past-year bookmarks |
| Dated meeting / board agenda | `/about/board-agendas/<YYYY-MM-DD>` | `/about/board-agendas/2026-11-12` | Chronological slug; archive list uses query filters |
| Filtered archive / list view | `/<path>?<param>=<value>` | `/about/board-agendas?year=2026&page=2`<br>`/rates/archive?utility=electric&year=2025` | Shareable, reloadable, and Back-button-safe without duplicate paths |
| Downloadable printable form | `/downloads/<name>.pdf` | `/downloads/water-leak-adjustment-form.pdf` | Linked *from* the canonical HTML page; never the primary landing URL |
| Third-party hosted tools *(if applicable)* | `/billing/pay` or `/outages/map` | `/billing/pay` | Assuming payment or outage-map engines run on vendor hosts, keep these Cedar Valley URLs as the stable entry pages so swapping vendors never breaks bookmarks |

---

## 3. Handling Cross-Cutting Topics Without Duplication

Every topic gets **one canonical parent and URL**. Other journeys connect to it through context-matched deep links, entry hubs, or query-param filters—never copied pages.

### Worked Example: Heat-Pump Rebate + Electric Time-of-Use Rates
- **Canonical homes:**
  - Heat-pump rebate lives solely at `/rebates/heat-pumps` (eligibility, incentive amounts, approved equipment/contractors, prerequisites, and application steps).
  - Electric time-of-use rates live solely at `/rates/electric` with anchor `#time-of-use` (peak/off-peak windows, seasonal pricing, enrollment criteria).
- **Bidirectional contextual links:**
  - On `/rebates/heat-pumps`, surface key prerequisites and next-step links in place, including a visually separated **Related pricing & next steps** block (distinct from the local `Rebates` sidebar):
    - `Check electric time-of-use rates` → deep-links directly to `/rates/electric#time-of-use` with a one-line note explaining why operating hours matter for heat-pump bills.
    - `Check meter requirements` → deep-links to `/service/meters` if a smart/TOU-capable meter is required before enrolling.
  - On `/rates/electric#time-of-use`, add a reciprocal contextual link:
    - `Installing a heat pump? View available rebates` → `/rebates/heat-pumps`.
- **Canonical breadcrumbs stay unchanged:** When a homeowner jumps from `/rebates/heat-pumps` to `/rates/electric#time-of-use`, the breadcrumb still reads `Home / Rates / Electric rates`, reflecting where the page actually lives rather than the visitor's prior click.

### Other Key Cross-Cutting Patterns
- **Commercial entry hub (shared services, zero clones):** `/commercial` serves as a concise audience entry hub for businesses, developers, and builders. It holds only genuinely business-specific pages (`/commercial/hookups`, `/commercial/specifications`) and links straight to the shared canonical `/rates/electric#commercial`, `/rates/water#commercial`, `/billing/pay`, `/outages/map`, and `/service/meters`—never creating a separate "Commercial billing" or "Commercial outage map" tree.
- **Water leak adjustment across three contexts:** Canonically at `/billing/water-leak-adjustment` (since the user task is adjusting a bill), with contextual links *into* it from `/billing/bill-guide` ("Unexpectedly high water bill?"), `/service/meters` ("Checking for a household leak"), and `/contact` (distinguishing private-side leaks from street main breaks).
- **Scaling multi-attribute rebates without cloning:** If the rebate catalog expands across utility (`electric`, `water`), customer type (`residential`, `commercial`), and equipment category, expose secondary dimensions as query-param filters on `/rebates` (e.g., `/rebates?utility=electric&customer=commercial`) instead of duplicating rebate pages inside `/commercial`.

---

## 4. Redirect & Alias Strategy (Zero Broken Bookmarks or Printed Links)

### Step 1: Build a Complete Legacy Inventory from Real Sources
Before writing rules, compile every live URL from:
- The existing CMS export and XML sitemap
- **Web server access logs** (capturing exact query-string combinations on `/portal.aspx?...`, PDF downloads, and bookmarked endpoints—verify real traffic rather than guessing IDs)
- Search-engine indexed URLs
- **Physical/printed inventory:** current and recent paper bills, payment envelopes, door hangers, magnets, welcome packets, and mailed brochures
- Customer-service notes on recurring dead links or common misspellings

### Step 2: Single-Hop `301` Mapping (Including Query-String Matching)
Map every moved URL **individually** to its closest live canonical destination in **one single hop** (`A → C`, never `A → B → C`). Do not bulk-redirect unrelated pages to the homepage.

Because legacy paths like `/portal.aspx?dept=elec&cat=42&id=918` store routing inside query strings, standard path-only redirects will fail. Implement an **exact query-parameter lookup table** at the web server/edge layer matching `path + dept + cat + id`.

| Legacy URL / type | HTTP status | Redirect target | Notes |
| --- | --- | --- | --- |
| `/portal.aspx?dept=elec&cat=42&id=918` *(example)* | `301` | Exact mapped canonical page confirmed in CMS ID export (e.g., `/rates/electric#time-of-use` or `/outages/map`) | Never guess from numeric IDs or dump all `/portal.aspx` traffic onto one generic hub |
| `/docs/2021_final_v3/water_leak_adj.pdf` | `301` | `/billing/water-leak-adjustment` | Sends visitors to current HTML eligibility rules and online submission (with the unversioned printable PDF linked there). If legal retention requires keeping the 2021 file, archive it labeled by year under `/about/public-records` rather than serving it as the live redirect target |
| Legacy bill-payment URL *(from logs/printed bills)* | `301` | `/billing/pay` | Protects homeowner bookmarks and mailed statements |
| Legacy outage-map URL *(from logs)* | `301` | `/outages/map` | Protects storm-time bookmarks |
| Rolling/current water-quality report URL or PDF | `301` | `/water-quality/reports` | Safe as a `301` because the target is evergreen and always displays the latest year |
| Explicitly year-dated historical water report PDF | `301` | `/water-quality/reports/<YYYY>` | Preserves citation accuracy for past years |
| Retired legacy pages with no equivalent | `404` / `410` | Helpful error page *(no redirect)* | Offer site search, top task links (`Pay bill`, `Outage map`, `Water quality`), and the 24/7 contact number instead of a confusing homepage bounce |

*Evergreen alias warning:* If you ever introduce a separate convenience route like `/water-quality/reports/latest` redirecting to a specific year (`/water-quality/reports/2026`), return a **temporary `302`**—never a `301`—so browsers do not cache 2026 permanently after 2027 publishes. Pointing bookmarks and printed bills directly to `/water-quality/reports` avoids that risk altogether.

### Step 3: Indefinite Vanity Aliases for Printed Bills & Collateral
Keep short, memorable aliases active **indefinitely** because paper bills, magnets, and brochures circulate for years:
- `/pay` → `301` → `/billing/pay`
- `/outage` → `301` → `/outages/map`
- `/water-report` → `301` → `/water-quality/reports`
- `/start` → `301` → `/service/start`
- `/rebates` (canonical itself)

Use these short aliases on future printed bill templates so any future CMS migration only requires updating one server rule.

### Step 4: Launch Hygiene & Post-Launch Checks
- **Collapse normalization into one hop:** Handle HTTP→HTTPS, uppercase→lowercase, trailing-slash stripping, and old→new path mapping in a single hop where possible.
- **Update all owned links at cutover:** Repoint every internal nav link, footer link, PDF cross-link, email/billing-reminder template, canonical tag, and XML sitemap straight to the final canonical URL so zero internal traffic relies on redirects.
- **Automated pre-launch verification:** Crawl every row in the legacy inventory and verify `301` (or intentional `404`/`410`), hop count of `1`, and a `200` final response.
- **Billing-cycle monitoring:** Monitor `404` logs, unmatched `/portal.aspx` query strings, and search-engine crawl errors closely right after launch—especially across the first few monthly billing cycles when homeowners pull out mailed statements—and patch any missed legacy IDs immediately.

---

## Open Groupings to Validate Before Build
Three genuine ambiguities in this structure are worth checking against real data before locking navigation:
1. **`Rates` as a top-level section vs. inside `Billing`:** Top-level `Rates` gives time-of-use and rate schedules unmistakable visibility, though some homeowners look for pricing under `Billing`.
2. **`Water leak adjustment` placement:** `Billing` fits the user's goal (getting a bill credit), while the phrase "water leak" could pull some visitors toward `Service` or `Water quality`.
3. **`Commercial hookups` discovery:** Confirm whether contractors/builders readily spot `Business & builders` in the footer and the cross-link from `/service/meters`.

**Smallest validation step:** Check existing server logs, internal site-search queries, zero-result searches, exit paths, and call-center questions first. Then run a brief **tree test** using neutral task prompts (for example, *"You installed a heat pump and want to see whether electricity costs less overnight"* and *"A broken pipe spiked your water bill and you want to request a credit"*) comparing the contested placements against a stated decision rule (keep a placement when testers land directly without backtracking; adjust if two branches split evenly). Run a separate **card sort** only if the full legacy CMS export surfaces substantial unlabeled content beyond the items listed here—and do not name a closed-sort bucket after a contested item.
