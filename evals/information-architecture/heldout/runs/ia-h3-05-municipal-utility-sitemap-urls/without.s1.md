### Design Principles

- **Organize by customer task, not department.** Customers think in tasks (*pay a bill, report an outage, check water quality*), not internal divisions (*Electric vs. Water*).
- **Stay shallow.** Six primary navigation items, key tasks within **1–2 clicks** of the homepage, and content URLs capped at **3 path segments** (excluding dated document archives).
- **Decouple menus from URLs slightly where helpful.** Primary nav groups tasks for humans; canonical URL prefixes represent durable concepts so a future menu reshuffle does not trigger mass redirects.
- **One canonical URL per topic.** Cross-cutting journeys link to and pull structured snippets from canonical pages rather than cloning content.

---

### 1. Shallow Site Structure

#### Persistent Utility Header (every page)
High-frequency and urgent actions sit above/beside the main nav so they never compete with browse sections:
- **Live Status Pill** *(conditional)* — Active outage count or boil-water advisory → `/outages` or `/water-quality/advisories`
- **Report Outage** — Quick link → `/outages/report`
- **Pay Bill** *(primary CTA button)* — → `/billing/pay`
- **My Account** — Login/portal gateway → `/account`
- **About & Board** *(subtle link)* — Civic transparency without crowding customer tasks → `/governance`
- **Search**, **Contact** (`/contact`), and **Language Switcher** (if serving multilingual households)

#### Primary Navigation (6 top-level sections + key second-level pages)

```text
Cedar Valley Water & Power (/)
├── 1. Billing & Rates                   /billing  (and canonical /rates)
│   ├── Pay Your Bill                    /billing/pay
│   ├── AutoPay, Paperless & Options     /billing/options
│   ├── Payment Plans & Assistance       /billing/assistance
│   ├── Leak Adjustments & Credits       /billing/leak-adjustment
│   ├── Understanding Your Bill          /billing/understanding-your-bill
│   └── Rate Schedules & Fees            /rates
│       ├── Electric Rates & TOU         /rates/electric  (/rates/electric/time-of-use)
│       ├── Water Rates & Tiers          /rates/water
│       ├── Commercial Rates             /rates/commercial
│       └── Fees, Deposits & Tariffs     /rates/fees
│
├── 2. Service & Moving                  /service
│   ├── Start Service                    /service/start
│   ├── Stop Service                     /service/stop
│   ├── Transfer Service                 /service/transfer
│   ├── Meters & Readings                /service/meters
│   └── Service Rules & Eligibility      /service/rules
│
├── 3. Outages & Safety                  /outages  (and canonical /safety)
│   ├── Live Outage Map                  /outages/map
│   ├── Report an Outage                 /outages/report
│   ├── Outage Alerts (SMS & Email)      /outages/alerts
│   ├── Restoration & Storm Prep         /outages/restoration
│   ├── Downed Lines & Gas/Water Hazards /safety/emergencies
│   └── Call Before You Dig (811)        /safety/dig-safe
│
├── 4. Water Quality                     /water-quality
│   ├── Annual Water Quality Reports     /water-quality/reports  (/latest, /2025, ...)
│   ├── Advisories & Boil-Water Notices  /water-quality/advisories
│   ├── Lead, Copper & PFAS Testing      /water-quality/testing
│   ├── Source & Treatment               /water-quality/treatment
│   └── Request Water Testing / Info     /water-quality/contact
│
├── 5. Rebates & Efficiency              /rebates
│   ├── Heat Pumps & Home Electrification /rebates/heat-pumps
│   ├── Electric Rebates                 /rebates/electric
│   ├── Water-Saving Rebates             /rebates/water
│   ├── Income-Qualified Programs        /rebates/income-qualified
│   ├── Commercial Rebates               /rebates/commercial
│   └── How to Apply & Check Status      /rebates/apply
│
└── 6. Business & Builders               /commercial
    ├── New Commercial Hookups           /commercial/new-connections
    ├── Subdivisions & Temporary Power   /commercial/construction
    ├── Engineering Specs & Standards    /commercial/developer-standards
    ├── Backflow & Industrial Compliance /commercial/backflow
    └── Key Account Contacts             /commercial/accounts
```

*Why `About & Board` sits in the utility bar and footer instead of primary nav:* Keeping the primary bar to 6 operational tasks prevents desktop/mobile wrapping and keeps emergency/billing tasks unmistakable, while civic items remain **1 click away** on every page via both the utility header and footer.

#### Footer Structure & Emergency Strip
- **Emergency & Contact Strip (top of footer):** 24/7 Power Outage / Downed Line number, 24/7 Water Main Break number, Customer Service hours & phone, TTY/Relay, walk-in office address, links to `/contact` and `/news`.
- **Col 1 — Customer Tasks:** Pay Bill, Start/Stop Service, Report an Outage, Outage Map, Water Quality Report, Leak Adjustment, Rebates.
- **Col 2 — Business & Rates:** Commercial Hookups, Developer Standards, Electric & Water Rates, Fees & Deposits, Backflow Compliance.
- **Col 3 — Governance & Transparency:** About Cedar Valley (`/governance`), Board of Directors (`/governance/board`), **Board Agendas & Minutes** (`/governance/board/meetings`), Budgets & Audits (`/governance/budgets`), Public Records Requests (`/governance/public-records`), Bids & RFPs (`/governance/procurement`), Careers (`/careers`).
- **Col 4 — Policies & Updates:** Accessibility, Privacy Policy, Terms of Use, Non-Discrimination / Title VI, Service Tariffs, News & Service Alerts (`/news`), Sign Up for Alerts (`/outages/alerts`).

#### Depth Check
| Prompt Need | Clicks from Home | Canonical URL |
|---|---|---|
| Pay bill / billing | 1 | `/billing/pay` |
| Outage reporting / map | 1 | `/outages/report`, `/outages/map` |
| Water quality reports | 1–2 | `/water-quality/reports/latest` |
| Rebate programs | 1–2 | `/rebates` (e.g., `/rebates/heat-pumps`) |
| Start / stop service | 2 (1 via menu) | `/service/start`, `/service/stop` |
| Commercial hookups | 2 (1 via menu) | `/commercial/new-connections` |
| Rate schedules | 1–2 | `/rates` (e.g., `/rates/electric/time-of-use`) |
| Board agendas | 1–2 | `/governance/board/meetings` |

---

### 2. Human-Readable URL & Permalink Scheme

#### Global URL Rules
1. **Format:** Lowercase ASCII, hyphens (`-`) only, no underscores, spaces, or `%20`.
2. **No extensions on pages:** Drop `.aspx`, `.html`, and `.php`.
3. **Consistent trailing-slash policy:** Pick **no trailing slash** (except root `/`) and 301-normalize trailing slashes automatically. Shorter on printed bills.
4. **No opaque CMS IDs or draft tags:** Never expose `?dept=&cat=&id=`, internal database keys, `final_v3`, `copy2`, or department org codes.
5. **Hard depth cap:** Maximum **3 path segments** for web pages (`/<section>/<category>/<item>`).
6. **Query-string discipline:** Reserve query parameters strictly for *non-canonical UI state* (site search `?q=`, table filters `?service=water&customer=residential`, map pan/zoom). Set `<link rel="canonical">` to the clean base URL so filtered states never fork indexable pages.
7. **HTML-first for forms and policies:** Never point printed bills or primary navigation straight at a raw PDF for living policies/forms (e.g., leak adjustments). Put a lightweight HTML landing page first so eligibility, deadlines, and links to both online submission and the downloadable PDF stay current and mobile-friendly.
8. **First-party gateway for third-party SaaS:** Keep vendor URLs (billing processor, outage map host, account portal) out of menus and print. Point users to first-party pages (`/billing/pay`, `/outages/map`, `/account`) or branded subdomains (`pay.cedarvalleywp.org`, `outagemap.cedarvalleywp.org`, `account.cedarvalleywp.org`) so swapping vendors later breaks zero bookmarks.

#### Evergreen vs. Dated Versioning
- **Recurring annual reports (e.g., Water Quality / CCR):**
  - **Evergreen bookmark URL:** `/water-quality/reports/latest` — serves the current report directly (or issues a **302**, never a 301, so browsers do not permanently cache last year's report).
  - **Immutable archive URLs:** `/water-quality/reports/2025`, `/water-quality/reports/2024`, plus `/documents/water-quality/ccr-2025.pdf` so regulatory citations never shift.
- **Forms & tariff PDFs (under `/documents/`):**
  - **Current forms:** Unversioned stable filename, e.g. `/documents/forms/water-leak-adjustment.pdf`. Put the effective date and revision number *inside* the PDF and on the HTML landing page (`/billing/leak-adjustment`), and move replaced copies to `/documents/archive/YYYY/` only when legally required.
  - **Tariffs & rate sheets:** Pair human-readable HTML rate pages (`/rates/electric/time-of-use`) with archived effective-dated PDFs (`/documents/rates/electric-tou-effective-2026-07-01.pdf`).
  - **Board meeting packets & minutes:** Chronological, predictable structure:
    - HTML meeting page: `/governance/board/meetings/2026-12-15`
    - Attached files: `/documents/board/2026/2026-12-15-agenda.pdf`, `...-packet.pdf`, `...-minutes.pdf`

#### Summary URL Namespace Table
| Namespace | Purpose | Example Canonical URL | Versioning |
|---|---|---|---|
| `/billing/*` | Payments, assistance, adjustments | `/billing/leak-adjustment` | Evergreen |
| `/rates/*` | Electric, water, commercial rates & fees | `/rates/electric/time-of-use` | Evergreen HTML + dated PDF |
| `/service/*` | Start, stop, transfer, meters | `/service/transfer` | Evergreen |
| `/outages/*`, `/safety/*` | Outage map, reporting, hazards | `/outages/map` | Evergreen |
| `/water-quality/*` | CCRs, testing, advisories | `/water-quality/reports/latest` | Evergreen `/latest` + `/YYYY` archive |
| `/rebates/*` | Efficiency & electrification rebates | `/rebates/heat-pumps` | Evergreen (program dates inside) |
| `/commercial/*` | Hookups, specs, backflow | `/commercial/developer-standards` | Evergreen |
| `/governance/*` | Board, agendas, budgets, records | `/governance/board/meetings/2026-12-15` | Dated meetings |
| `/guides/*` | Optional cross-cutting checklists | `/guides/heat-pump-upgrade` | Evergreen (links/transcludes only) |
| `/documents/*` | Downloadable PDFs & forms | `/documents/forms/water-leak-adjustment.pdf` | Stable forms; dated records |

---

### 3. Handling Cross-Cutting Topics Without Duplicating Pages

Take a homeowner who wants to **apply for a heat-pump rebate AND check electric time-of-use (TOU) rates**:

1. **Strict Single Canonical Ownership**
   - `/rebates/heat-pumps` is the *only* page defining rebate eligibility, incentive amounts, contractor requirements, and the application link.
   - `/rates/electric/time-of-use` is the *only* page defining peak/off-peak windows, seasonal pricing, effective dates, and tariff PDFs.
   - You never create `/rates/heat-pumps` or `/rebates/time-of-use-rates`.

2. **Orthogonal Taxonomy Metadata (Not Duplicate Folders)**
   Tag every page across four controlled facets in the CMS:
   - **Utility:** `electric`, `water`
   - **Audience:** `residential`, `commercial`, `builder-developer`, `income-qualified`
   - **Task/Intent:** `billing`, `moving`, `outage-emergency`, `upgrades-savings`, `compliance`, `governance`
   - **Topic:** `heat-pumps`, `time-of-use`, `ev-solar`, `leak-response`, `lead-copper`

   Hub pages (like `/rebates` or `/rates`) expose filter pills driven by those tags without creating separate cloned pages.

3. **Single-Sourced Structured Data Objects**
   Store volatile values as structured CMS entries rather than pasted prose:
   - A **Rate Entry** (`tou_residential`: effective date, peak hours, peak/off-peak $/kWh, tariff PDF ref).
   - A **Rebate Entry** (`heat_pump_res`: rebate cap, bonus eligibility, expiration date, application URL).
   Whenever another page references those figures, it embeds the structured record. When the board changes TOU pricing on July 1, both `/rates/electric/time-of-use` and the summary callout on `/rebates/heat-pumps` update simultaneously.

4. **Bidirectional "Complete Your Task" Relationship Blocks**
   Give every content template a curated `related_items` reference list (storing canonical page IDs, not copied text):
   - On `/rebates/heat-pumps`: a **"Pair with Time-of-Use Rates"** block renders a live summary card (current peak/off-peak window pulled from `tou_residential`) and links straight to `/rates/electric/time-of-use`.
   - On `/rates/electric/time-of-use`: a **"Lower Your Peak-Hour Bill"** block links back to `/rebates/heat-pumps`, smart thermostats, and load-shifting tips.

5. **Thin Orchestration Guides (Optional)**
   For high-demand multi-step goals, publish a slim checklist under `/guides/` (e.g., `/guides/heat-pump-upgrade`) containing *only* step sequencing and prerequisite reminders:
   - Step 1: Check your current rate & compare TOU → *links to `/rates/electric/time-of-use`*
   - Step 2: Check rebate eligibility before purchasing → *links to `/rebates/heat-pumps`*
   - Step 3: Schedule installation & submit receipt → *links to `/rebates/apply`*
   It contains zero copied rate tables, dollar caps, or PDFs.

6. **Navigation Shortcuts with One Breadcrumb Home**
   Mega-menus can include labeled secondary shortcuts (e.g., inside **Rebates**, show *"Time-of-Use Rates → in Billing & Rates"*), but the destination page always renders its single owning breadcrumb (`Home > Billing & Rates > Rate Schedules > Electric > Time-of-Use`).

7. **Other Utility Cross-Cutting Examples (Same Pattern)**
   - **Commercial hookup + commercial rates + developer specs:** `/commercial/new-connections` embeds structured references to `/rates/commercial` and `/commercial/developer-standards`.
   - **High water bill + leak adjustment + water rebates:** `/billing/leak-adjustment` links to `/rebates/water` (smart leak detectors/low-flow fixtures) and `/guides/high-water-bill` sequences the steps.
   - **Payment assistance + efficiency upgrades:** `/billing/assistance` cross-links to `/rebates/income-qualified` using the `income-qualified` audience tag.

8. **Editorial Governance Rule**
   Assign one content owner per top-level namespace (Rates team owns `/rates/*`, Energy Programs owns `/rebates/*`, Customer Service owns `/billing/*` and `/service/*`). Prohibit pasting tariff numbers, rebate caps, or form links inline inside unrelated body copy—editors must insert a structured reference or link to the canonical URL.

---

### 4. Migration Redirect & Alias Strategy

#### Step 1: Discovery & 4-Tier Prioritization
Before writing redirect rules, combine:
- A full crawl of the existing site **plus** 12–24 months of **web server/CDN logs** (specifically capturing query-string URLs like `/portal.aspx?dept=...&cat=...&id=...`, which standard crawlers and redirect plugins routinely drop).
- Analytics, Search Console, and inbound external links (state regulators linking to CCRs, city/county GIS, local news).
- An **offline/print URL audit**: front and back of paper bills, bill inserts, shutoff/door-hanger notices, fridge magnets, vehicle decals, IVR scripts, automated emails, SMS outage alerts, and HOA/realtor welcome packets.

Group every legacy URL into four tiers:
- **Tier 1 (Zero-Failure Critical):** Outage map, outage report, bill pay, current water quality report, start/stop service, leak adjustment, and *every* URL printed on bills, notices, or SMS alerts.
- **Tier 2 (High-Traffic & External):** Rate schedules, rebate applications, board agendas, commercial hookups, top search-indexed pages, regulator backlinks.
- **Tier 3 (Regulatory & Historical Archives):** Past-year CCRs, superseded rate tariffs, archived board packets/minutes, engineering specs.
- **Tier 4 (Obsolete / Zero Value):** Expired one-off promos, duplicate test pages, dead RFPs → return **410 Gone** rather than dumping users onto the homepage (blanket homepage redirects create frustrating soft-404s).

#### Step 2: Redirect Architecture & Query-String Handling
- **Run redirects at the edge/reverse proxy** (CDN worker, Nginx, IIS rewrite, or platform edge rules)—never client-side JavaScript or meta-refresh.
- **Single-hop only:** Map `old → final canonical` directly (avoid `A → B → C` chains).
- **Normalize before matching:** Lowercase path, strip trailing slashes, decode encoding, and normalize query-parameter order for `/portal.aspx` requests.
- **Explicit two-stage lookup for legacy CMS URLs** (`/portal.aspx?dept=...&cat=...&id=...`):
  1. Exact lookup on normalized `(dept, cat, id)` mapped from the legacy CMS database export.
  2. Fallback lookup on `(dept, cat)` to the *nearest relevant category hub* (never the homepage) for unmapped long-tail IDs.
- **PDF redirect rule (HTML vs. immutable PDF):**
  - *Living forms/policies* (like `water_leak_adj.pdf`): redirect **301** to the HTML landing page (`/billing/leak-adjustment`) so bookmarked users see current deadlines/rules alongside the button for the current fillable PDF (`/documents/forms/water-leak-adjustment.pdf`).
  - *Historical/immutable citations* (like a 2021 CCR or past board packet): redirect **301** straight to the archived PDF (`/documents/water-quality/ccr-2021.pdf`) so researchers and regulators keep the exact cited year.

#### Illustrative Legacy Mapping Table
| Legacy URL / Pattern | Status | Target URL | Rationale / Note |
|---|---|---|---|
| `/portal.aspx?dept=elec&cat=42&id=918` | `301` | Exact canonical target *(verify `id=918` in CMS export—e.g. `/rebates/heat-pumps` or `/rates/electric/time-of-use`)* | Never guess opaque query IDs; resolve from DB map. |
| `/portal.aspx?dept=elec&cat=42` *(unmatched `id`)* | `301` | Nearest category hub (e.g., `/rebates/electric` or `/rates/electric`) | Category fallback beats dropping users on `/`. |
| `/docs/2021_final_v3/water_leak_adj.pdf` | `301` | `/billing/leak-adjustment` | Sends users to current rules + current PDF link instead of an outdated 2021 form. |
| `/docs/2021_final_v3/ccr_2021.pdf` | `301` | `/documents/water-quality/ccr-2021.pdf` | Preserves immutable historical citation. |
| `/docs/old_agenda_*.pdf` | `301` | `/documents/board/YYYY/YYYY-MM-DD-agenda.pdf` (or `/governance/board/meetings` if unmapped) | Keeps board record citations intact. |
| `/old-promo-2022` *(no replacement)* | `410` | *(none — custom 410 template)* | Cleanly de-indexes dead content instead of soft-404ing. |

#### Step 3: HTTP Status Code Discipline
- **`301` Permanent:** Retired legacy paths, renamed slugs, old `/docs/` files.
- **`308` Permanent (method-preserving):** Any legacy endpoint receiving `POST` requests (e.g., form submissions or payment vendor callbacks).
- **`302` Temporary:** Moving pointers whose target changes over time—specifically `/water-quality/reports/latest` if it redirects to `/water-quality/reports/2026`, and short aliases pointing to swappable third-party portals (`/pay`, `/outage-map`). Using `302` prevents browsers from caching a stale vendor endpoint or last year's report indefinitely.
- **`410` Gone:** Permanently retired pages with no successor.
- **Recovery `404` page:** Top 5 quick links (Pay Bill, Report Outage, Outage Map, Water Quality Report, Start/Stop Service), search box, 24/7 emergency phone numbers, and a "Report a broken link" link.

#### Step 4: Permanent Branded Short Aliases (for Print, QR Codes & SMS)
Reserve a short, protected allowlist in the CMS (so editors cannot overwrite them) for all future printed bills, door hangers, trucks, magnets, IVR scripts, and QR codes:

| Printed / Short Alias | Status | Destination |
|---|---|---|
| `cedarvalleywp.org/pay` | `302` | `/billing/pay` (or payment gateway) |
| `cedarvalleywp.org/outage` | `302` | `/outages` |
| `cedarvalleywp.org/map` | `302` | `/outages/map` |
| `cedarvalleywp.org/ccr` / `/water-report` | `302` | `/water-quality/reports/latest` |
| `cedarvalleywp.org/leak` | `301` | `/billing/leak-adjustment` |
| `cedarvalleywp.org/rates` | `301` | `/rates` |
| `cedarvalleywp.org/rebates` | `301` | `/rebates` |
| `cedarvalleywp.org/move` | `301` | `/service` |
| `cedarvalleywp.org/board` | `301` | `/governance/board` |
| `cedarvalleywp.org/specs` | `301` | `/commercial/developer-standards` |

*Print rule:* Never encode a raw PDF URL or third-party vendor URL into a QR code or bill template—always encode the first-party alias above.

#### Step 5: Validation, Cutover & Retention
1. **Redirect Ledger (Source of Truth):** Track `source_url`, `target_url`, `status_code`, `tier`, `owner`, `source_evidence`, and `verified_date` in version control.
2. **Automated Pre-Launch QA:** Run script checks against staging for **every Tier 1–3 URL** (including mixed case, trailing slashes, and query strings). Assert exact status code, destination returns `200 OK`, **zero redirect chains** (>1 hop), zero loops, and separate tests for any `POST`/callback URLs.
3. **Low-Risk Cutover Window:** Launch mid-month outside billing due-date spikes and severe weather forecasts. Lower DNS TTL beforehand and keep a read-only snapshot of the legacy site privately accessible for fast lookup during the first 30 days.
4. **Post-Launch Hygiene & Monitoring (Days 1–90+):**
   - Rewrite all *internal* links, nav menus, email templates, and XML sitemaps to point straight to canonical URLs (no internal redirects).
   - Review 404/4xx logs **daily for weeks 1–2**, then **weekly through day 90**, paying special attention to seasonal bookmarks (spring CCR traffic, winter storms, annual audits) hitting `/portal.aspx`. Patch legitimate misses within 24–48 hours.
   - Notify external partners (state water regulator, city/county GIS, print vendor, SMS/IVR vendors) so templates pick up canonical URLs or short aliases on their next reprint cycle.
   - Keep redirected URLs clean (do *not* append `?from=old`). If desired, display a dismissible inline banner via referrer/session flag: *"We reorganized our site—update your bookmark to this address."*
5. **Retention Horizon:**
   - **Printed-bill, outage, payment, and CCR legacy URLs:** Keep **indefinitely** (5–10+ years minimum—edge rules cost virtually nothing, while fridge magnets and paper handouts circulate for years).
   - **Other `/portal.aspx?...` and `/docs/*` rules:** Minimum **3–5 years**; retire an individual rule only after 12 consecutive months of zero real-user/external-referrer traffic and confirmation no active print piece uses it.
   - **Branded short aliases (`/pay`, `/ccr`, `/outage`, `/leak`, `/move`, `/board`):** **Permanent.**
