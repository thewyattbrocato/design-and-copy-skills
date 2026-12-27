Below is a task-first information architecture, URL/permalink standard, cross-cutting content model, and migration/redirect plan for **Cedar Valley Water & Power** (using `cedarvalleywp.org` as a placeholder domain).

The core principle is **organize around resident and business tasks, not internal departments**: people don’t think in `dept=elec` vs. `dept=water` silos—they come to report an outage, pay a bill, check water quality, or connect service.

---

## 1. Shallow Site Structure

Aim for **6 primary nav items**, **2 persistent action buttons**, a lightweight **utility bar**, and a structured **footer**. Every core task sits 1–2 clicks from the homepage and no deeper than level 2–3.

### Global Chrome (Every Page)
* **Conditional Emergency Alert Strip** *(hidden unless active)*: Full-width banner for major outages, boil-water notices, or storm restoration updates linking to `/outages/map` or `/outages/water-alerts`.
* **Utility Bar** *(subtle top row)*: `About & Board` · `Contact` · `Language` · `Search` · `My Account` (portal sign-in)
* **Primary Header Action Buttons** *(right side; sticky bar on mobile)*: **Report Outage** (`/outages/report`) and **Pay Bill** (`/billing/pay`)

### Primary Navigation (Top-Level & Key Second-Level Pages)

| Top-Level Section | Root URL | Key Second-Level Pages (and notable Level 3) |
| :--- | :--- | :--- |
| **Outages & Alerts** | `/outages` | `/outages/map` (live outage map — bookmarkable)<br>`/outages/report` (power outage, water main break, streetlight)<br>`/outages/water-alerts` (boil notices, hydrant flushing, active advisories)<br>`/outages/planned` (scheduled maintenance & restorations)<br>`/outages/alerts` (SMS/email alert signup)<br>`/outages/safety` (downed lines, shutoff valves, storm prep) |
| **Billing** | `/billing` | `/billing/pay` (guest one-time pay, phone/drop-box/in-person options)<br>`/billing/autopay` (AutoPay, paperless, budget billing)<br>`/billing/how-to-read` (bill explainer, meter reading, usage guide)<br>`/billing/leak-adjustment` *(replaces raw 2021 PDF)* — eligibility, steps, current form<br>`/billing/assistance` (payment plans, shutoff protection, hardship aid)<br>`/billing/policies` (late fees, deposits, returned-payment rules) |
| **Rates** | `/rates` | `/rates/electric` *(L3: `/rates/electric/residential`, `/rates/electric/time-of-use`, `/rates/electric/commercial`, `/rates/electric/solar-net-metering`)*<br>`/rates/water` *(L3: `/rates/water/residential`, `/rates/water/commercial`, `/rates/water/irrigation`)*<br>`/rates/fees` (connection, meter, service fees)<br>`/rates/calculator` (estimate bill / compare TOU vs. flat)<br>`/rates/archive` (superseded historical tariff schedules) |
| **Service & Hookups** | `/service` | `/service/start-stop` (move-in, move-out, transfer; L3: `/start`, `/stop`, `/transfer`)<br>`/service/landlords` (revert-to-owner agreements, multi-unit billing)<br>`/service/commercial-hookups` (new builds, upgrades, load letters; L3: `/electric`, `/water`, `/developer-checklist`, `/specs`)<br>`/service/upgrades` (residential panel/meter/service-line upgrades)<br>`/service/call-before-you-dig` (utility locating & easements) |
| **Rebates & Savings** | `/rebates` | `/rebates/heat-pumps` (eligibility, amounts, contractor list, apply)<br>`/rebates/smart-thermostats`<br>`/rebates/water-efficiency` (toilets, irrigation controllers, turf)<br>`/rebates/appliances-and-ev` (chargers, HP water heaters, washers)<br>`/rebates/income-qualified` (weatherization, free audits)<br>`/rebates/commercial` (lighting, HVAC, custom business incentives) |
| **Water Quality** | `/water-quality` | `/water-quality/annual-report` *(evergreen URL serving the latest Consumer Confidence Report — bookmarkable)*<br>`/water-quality/reports` *(archive hub; L3: `/water-quality/reports/2025`, `/2024`, etc.)*<br>`/water-quality/testing-and-sources` (watershed, treatment, PFAS, hardness)<br>`/water-quality/lead-and-copper` (inventory lookup, filter guidance)<br>`/water-quality/taste-and-odor` (common issues, when to call) |

### Footer Structure (4 Columns)
1. **Quick Tasks**: Pay Bill, Outage Map, Report Outage / Main Break, Start or Stop Service, Current Water Quality Report, Leak Adjustment.
2. **Board & Governance** *(also reachable from `About & Board` in the Utility Bar)*:
   * Board Overview & Members (`/board`)
   * Agendas & Packets (`/board/agendas` — upcoming + filterable archive; individual meetings at `/board/meetings/2026-12-15`)
   * Minutes & Recordings (`/board/minutes`)
   * Public Comment (`/board/public-comment`)
   * Budgets & Annual Financials (`/board/budgets`)
   * Public Records Requests (`/about/public-records`) & Bids/RFPs (`/about/procurement`)
3. **About & Policies**: Service Area Map (`/about/service-area`), News & Public Notices (`/news`), Careers (`/about/careers`), Customer Rights & Policies (`/about/policies`), Accessibility (`/about/accessibility`), Privacy & Terms (`/about/privacy`).
4. **Contact & Emergencies**: 24/7 electric outage and water-emergency phone lines, billing/office hours, walk-in address & payment drop-box location, and `/about/contact`.

> **Why keep `Board & Governance` out of primary nav?** Residents use outages, billing, rates, service, rebates, and water quality constantly, while board/governance is high-transparency but lower daily volume. Putting `About & Board` in the Utility Bar and expanding full links in the Footer keeps every board page 1 click away without crowding the core utility menu.

---

## 2. Predictable URL & Permalink Scheme

### Standard Rules
1. **Format**: Lowercase ASCII, hyphens (`-`) only, no underscores, no spaces, no file extensions (`.aspx`, `.html`).
2. **Trailing slash policy**: Pick one and 301-enforce it globally. **No trailing slash** (e.g., `/water-quality/annual-report`) reads and prints cleanly on paper bills and mailers.
3. **No opaque CMS parameters**: Canonical URLs never include `?dept=`, `?cat=`, `?id=`, or session tokens. Query parameters are allowed *only* for transient view state, search, or filtering (e.g., `?year=2025`, `?type=electric`, `?utm_*`), with `<link rel="canonical">` pointing to the clean base URL.
4. **Maximum depth**: 1–3 segments for HTML pages (`/section/topic` or `/section/group/page`).
5. **Evergreen vs. Dated URLs**:
   * **Living pages** (programs, tariffs, forms, "current" report) never include years or version numbers (`final`, `v3`, `new`). Example: `/water-quality/annual-report` always displays the latest report.
   * **Time-bound public records** put an explicit ISO date or 4-digit year in a fixed slot:
     * Annual CCR archive: `/water-quality/reports/2025`
     * Board meeting records: `/board/meetings/2026-12-15`
     * Superseded rate tariffs: `/rates/archive/2025-electric-residential`
6. **HTML first, stable file paths second**:
   * Every form, rate schedule, and adjustment policy gets an **accessible, mobile-friendly HTML landing page** explaining rules and eligibility—not a bare PDF.
   * Downloadable PDFs live at versionless paths under `/files/<category>/<descriptive-slug>.pdf` (e.g., `/files/billing/water-leak-adjustment-form.pdf`). Updating a form replaces the file *in place* while storing legally required historical versions under `/files/archive/<category>/<slug>-<year>.pdf`.
7. **Vendor portals behind owned subdomains**: Wrap third-party payment, outage-map, and account vendors behind clean utility-owned subdomains (`pay.cedarvalleywp.org`, `outages.cedarvalleywp.org`, `account.cedarvalleywp.org`) so swapping vendors later never breaks bookmarks or printed instructions.
8. **Short vanity URLs for print & bills**: Keep ultra-short, spoken/QR-friendly aliases (`/pay`, `/outages`, `/rates`, `/rebates`, `/leak`, `/water-report`, `/board`) that route to canonical destinations (see redirect semantics in Section 4).

### Legacy → New URL Mapping Examples

| Content Type | Legacy Messy Pattern | New Canonical URL | Notes |
| :--- | :--- | :--- | :--- |
| Portal item (e.g., TOU or outage) | `/portal.aspx?dept=elec&cat=42&id=918` | `/rates/electric/time-of-use` *(or exact target determined by ID audit)* | No dept/category/ID params |
| Water leak adjustment PDF | `/docs/2021_final_v3/water_leak_adj.pdf` | `/billing/leak-adjustment` *(HTML)* + `/files/billing/water-leak-adjustment-form.pdf` | Strips `2021_final_v3` & underscores |
| Outage map | `/portal.aspx?dept=elec&cat=10&id=1` | `/outages/map` *(proxies/links `outages.cedarvalleywp.org`)* | Evergreen bookmark target |
| Payment page | `/portal.aspx?dept=bill&cat=1&id=12` | `/billing/pay` *(print alias: `/pay`)* | Vendor-independent entry page |
| Latest water quality report | `/docs/2025_ccr_final_v2.pdf` | `/water-quality/annual-report` *(archive: `/water-quality/reports/2025`)* | Always resolves to newest CCR |
| Heat-pump rebate | `/portal.aspx?dept=elec&cat=77&id=404` | `/rebates/heat-pumps` | Single program owner |
| Commercial hookup guide | `/docs/dev_manual_2022_v4.pdf` | `/service/commercial-hookups` | HTML guide + versionless spec PDFs |
| Board meeting agenda | `/portal.aspx?dept=admin&cat=9&id=881` | `/board/meetings/2026-12-15` *(hub: `/board/agendas`)* | ISO date for reliable sorting |

---

## 3. Handling Cross-Cutting Topics Without Duplication

Rule: **One intent = one canonical URL = one owning team = one source of truth.** Never clone a rate table into `/rebates` or copy rebate rules into `/rates`.

### Mechanism: Structured Taxonomy + Reusable Blocks + Reciprocal Links
1. **Shared CMS Taxonomy** (attached to every page/record, not encoded in duplicate folder paths):
   * `utility`: `electric` · `water` · `both`
   * `audience`: `residential` · `commercial` · `builder` · `landlord` · `income-qualified`
   * `topics`: `heat-pump` · `time-of-use` · `ev` · `solar` · `leak` · `conservation` · `lead-copper` · `new-connection`
   * Users filtering `/rebates` or `/rates` by `electric`, `residential`, or `heat-pump` see the same canonical item surfaced in multiple views with zero duplicate URLs.
2. **Structured Data Objects for Volatile Numbers**: Rate values ($/kWh, peak hours, effective dates), rebate caps, and emergency phone numbers live once in dedicated CMS data entries (e.g., `tariff: elec-tou-residential`). Any page that references them pulls the live value rather than hardcoding text that goes stale after a board rate vote.
3. **Curated Relationship Slots**: Every canonical page template has a lightweight **"Related / Next Step"** module populated via CMS tags or manual relationships so users move naturally across sections.

### Walkthrough: Heat-Pump Rebate + Electric Time-of-Use Rates
A homeowner installing a heat pump needs both the **rebate application** and **TOU rate details**:

* **Canonical Owner A — `/rebates/heat-pumps`** *(owns: eligibility, rebate amounts, approved equipment/contractors, application flow, deadlines)*
  * Includes a **"Pair with Time-of-Use Rates"** callout card that embeds a live summary strip pulled from the `elec-tou-residential` data record (current off-peak/peak window + effective date) and links directly to `/rates/electric/time-of-use` and `/rates/calculator`.
* **Canonical Owner B — `/rates/electric/time-of-use`** *(owns: official tariff table, seasonal peak hours, rate riders, effective date, PDF tariff sheet, enrollment instructions)*
  * Includes a **"Planning an upgrade?"** reciprocal card linking to `/rebates/heat-pumps` and `/rebates/appliances-and-ev`.
* **Optional Guided Journey / Tool**: A single interactive hub like `/rates/calculator` or a "Before You Apply" checklist step inside `/rebates/heat-pumps` references both canonical entries without creating a third copy of either policy or table.

### Other Common Cross-Cuts

| Cross-Cutting User Goal | Primary Canonical Page | Connected Canonical Pages (Linked / Embedded) |
| :--- | :--- | :--- |
| High water bill from a pipe leak | `/billing/leak-adjustment` | `/billing/assistance` (payment plan while pending), `/water-quality/taste-and-odor` or meter-check guide, `/rebates/water-efficiency` |
| Contractor planning a commercial build | `/service/commercial-hookups` | `/rates/electric/commercial`, `/rates/water/commercial`, `/rates/fees`, `/rebates/commercial`, `/service/call-before-you-dig` |
| Moving into a new home | `/service/start-stop` | `/billing/autopay`, `/outages/alerts`, `/water-quality/annual-report`, `/rates/electric/time-of-use` |
| Hearing about a proposed rate hike | `/board/agendas` | `/rates/electric` (proposed vs. current clearly labeled), `/board/public-comment` |

**Anti-duplication guardrails**: Assign every page a named owner, `review_date`, and single `<link rel="canonical">`. Restrict CMS publishing so staff cannot upload duplicate PDF copies of rate sheets inside program folders.

---

## 4. Migration, Redirect & Alias Strategy

Because utility bookmarks, backlinks, and printed bills live for years, treat every previously published URL as a long-term commitment.

### A. Pre-Launch Inventory & Classification
1. **Gather every legacy URL source**:
   * Full crawl of the current CMS + exported database map of `portal.aspx` IDs.
   * **12–24 months of server/CDN logs** (a 90-day window misses seasonal spikes like the annual CCR water-quality report and winter storm outages).
   * Search Console / analytics top landing pages and inbound external links (city sites, news, realtors, contractors).
   * **Offline & print audit**: Paper bill templates, shutoff/late notices, door hangers, fridge magnets, QR codes, automated phone/IVR messages, PDF footers, and vendor confirmation emails.
2. **Assign one of four explicit actions** to every URL (never mass-redirect unknown URLs to the homepage, which creates soft-404s and frustrates residents):
   * **301 Permanent Redirect** → exact matching new page.
   * **301 Permanent Redirect** → closest parent hub (when content was merged or retired into a broader guide).
   * **Controlled Alias (302/307)** → mutable print/QR vanity links and rotating "latest" destinations.
   * **410 Gone** → obsolete temporary notices/drafts with negligible traffic and no print/civic links.

### B. Technical Handling for Messy Legacy URLs
* **Query-string matching for `/portal.aspx?...`**: Many static redirect files ignore query strings. Implement the lookup map at the **edge / reverse proxy / server rewrite layer** matching on `(lowercase_path, dept, cat, id)` while ignoring tracking/session parameters (`sid=`, `utm_*`, `fbclid=`).
* **Case normalization**: Legacy IIS/ASPX URLs are case-insensitive, whereas modern Linux/CDN hosts are case-sensitive. Normalize incoming paths to lowercase before rule matching.
* **Unknown `/portal.aspx` fallback**: Any unmapped ID hits a dedicated, helpful transition page (`/help/page-moved`) displaying top tasks (`Pay Bill`, `Outage Map`, `Water Quality`, `Rebates`, `Board Agendas`) and a search box—never a blank 404 or silent homepage redirect.
* **Old PDF handling**:
  * *Active/updated forms* like `/docs/2021_final_v3/water_leak_adj.pdf` → **301 to `/billing/leak-adjustment`** (the HTML page) so residents see current eligibility rules and download the latest form instead of submitting an outdated 2021 PDF.
  * *Immutable public records* (e.g., signed 2021 CCR, past board packets) → **301 to `/files/archive/...`** (or the year's archive HTML page) so citations and compliance links stay intact.
* **Single-hop rule**: Flatten all redirects so old URLs jump straight to their final canonical target in **1 hop** (combining `http → https`, `www → apex`, trailing-slash stripping, and path rewrite together). No `A → B → C` chains or loops.

### C. 301 vs. 302: Bookmarks vs. Printed Bill Links

| URL Category | Status Code | Why & Retention |
| :--- | :--- | :--- |
| Retired CMS pages & PDFs (`/portal.aspx?...`, `/docs/2021_final_v3/...`) | **301 Permanent** | Tells browsers and search engines to update bookmarks and transfer SEO equity. Keep **indefinitely** (minimum 3 years; practically permanent since an edge lookup table costs almost nothing). |
| Printed bill shortlinks & QR codes (`/pay`, `/outages`, `/leak`, `/water-report`) | **302 / 307 Temporary** *(or HTTP 200 canonical hub)* | Printed bills, magnets, and QR codes sit in homes for 5–10+ years. Using 302 prevents browsers/devices from permanently caching a destination if you switch payment vendors or update the annual report target. Treat every printed URL as a **permanent contract**. |
| Evergreen "latest" report (`/water-quality/annual-report`) | **HTTP 200** *(self-canonical)* | Always renders the newest report summary + download link, linking older years to `/water-quality/reports/YYYY`. Bookmarks never need updating. |
| Vendor-hosted bookmarks (payment / outage map) | **Coordinated subdomain/TLS handoff** | Keep old vendor domains or redirect rules active with valid HTTPS certificates so bookmarked payment links never throw security warnings. |

### D. Rollout, QA & Post-Launch Monitoring
1. **Automated pre-launch test suite**: Run every row of the master redirect CSV (`legacy_url → expected_status → expected_target`), including mixed-case paths, reordered query strings, trailing slashes, and real scans of every active QR code from printed bills.
2. **Low-risk launch timing**: Schedule DNS/cutover outside severe-weather forecasts, billing due-date peaks, and board-meeting release days, with an instant rollback option on the redirect table.
3. **Optional subtle bookmark nudge (60–90 days)**: Show a small dismissible banner for redirected visitors (*"We updated our website — please update your bookmark to `cedarvalleywp.org/outages/map`"*) using a lightweight redirect flag header/session cookie rather than query parameters like `?moved=1` (so search engines never index flagged URLs).
4. **Post-launch monitoring**: Review 404/410 logs, Search Console coverage, top-hit redirects, and call-center feedback daily for the first 2 weeks, monthly through Day 90, and again during the **first annual CCR release** and **first major outage/storm**—patching any missed legacy URLs with 301s immediately.
