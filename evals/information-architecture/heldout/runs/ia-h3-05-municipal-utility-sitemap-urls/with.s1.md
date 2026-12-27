Assuming residential homeowners and tenants are the primary audience—with businesses, builders, and civic stakeholders as secondary audiences—this redesign groups pages by user task rather than internal departments (`elec` vs. `water`), demotes B2B and governance pages out of the main bar, and keeps every destination at a single canonical URL.

---

### 1. Site Structure

#### Utility strip (top right on every page)
High-frequency shortcuts that point directly to canonical pages (never duplicate pages), paired with forgiving site search (matching titles, headings, synonyms, and legacy document terms) without adding multi-facet sidebars to informational pages:

- **Pay bill** → `/billing/pay` *(primary action button)*
- **Report outage** → `/outages/report` *(high-visibility emergency shortcut)*
- **Sign in** → `/account`
- **Contact** → `/contact` *(24/7 outage phone line, customer service hours, drop boxes)*
- **Search** → `/search`

*(If the service territory serves multilingual households, place the language switcher in this utility strip.)*

#### Primary navigation (5 sections, single-level dropdowns)
Every top-level label is a real hub page as well as a dropdown trigger—no nested cascading flyouts, no catch-all `Resources` or `Misc` buckets, and no internal department split. Each branch holds 3–5 second-level pages (21 total second-level pages across 5 hubs):

| Top-level section | Canonical URL | Key second-level pages (URL) |
| --- | --- | --- |
| **Billing & rates** | `/billing` | • Pay a bill (`/billing/pay`)<br>• Payment options & autopay (`/billing/payment-options`)<br>• Rate schedules (`/billing/rates`) — includes section anchors `#electric-residential`, `#electric-time-of-use`, `#water-residential`, `#commercial`, `#fees`<br>• Water leak adjustments (`/billing/leak-adjustments`)<br>• Bill assistance & payment plans (`/billing/assistance`) |
| **Outages** | `/outages` | • Outage map (`/outages/map`)<br>• Report an outage (`/outages/report`)<br>• Outage alerts (`/outages/alerts`)<br>• Restoration & storm safety (`/outages/safety`) |
| **Start & stop service** | `/service` | • Start service (`/service/start`)<br>• Stop service (`/service/stop`)<br>• Transfer service (`/service/transfer`)<br>• Service rules & deposits (`/service/rules`) |
| **Water quality** | `/water-quality` | • Annual water quality reports (`/water-quality/reports`) — always features the latest report, with dated archives at `/water-quality/reports/{year}`<br>• Testing & water advisories (`/water-quality/advisories`)<br>• Water sources & treatment (`/water-quality/sources`) |
| **Rebates & savings** | `/rebates` | • Heat pump rebates (`/rebates/heat-pump`)<br>• Appliance & HVAC rebates (`/rebates/appliances`)<br>• Water conservation rebates (`/rebates/water-conservation`)<br>• How to apply & track status (`/rebates/apply`)<br>• Energy & water saving tips (`/rebates/tips`) |

#### Why this grouping holds up
- **Bookmarks stay first-class:** `Outage map`, `Pay a bill`, and `Annual water quality reports` sit at predictable second-level homes right under the task a homeowner expects.
- **Clarity over forced symmetry:** `Start & stop service` keeps its plain action label instead of being disguised under a vague noun like `Service`, because residents recognize the exact task immediately.
- **Water quality gets a top-level slot without splitting the site by department:** It is a specific, frequently bookmarked homeowner topic—not an org-chart mirror of `Water` vs. `Electric`—so billing, outages, and rate schedules stay unified across both utilities.
- **No filler folders or format buckets:** Policies like `Water leak adjustments` live inside `Billing & rates` (the task they serve) rather than a generic `Forms` or `Documents` folder.

#### Structured footer (4 compact columns)
Specialist, B2B, governance, institutional, and legal destinations stay reachable on every page without crowding the homeowner menu:

- **Business & builders** (`/business`) — audience entry hub with business-only pages plus cross-links to shared canonical pages:
  - Commercial hookups (`/business/commercial-hookups`)
  - Contractor & builder specs (`/business/contractor-specs`)
  - Commercial rates → *cross-link to* `/billing/rates#commercial`
  - Pay a business bill → *cross-link to* `/billing/pay`
- **Governance & public records** (`/governance`) — chronologically ordered where dates matter:
  - Board agendas & minutes (`/governance/board-agendas`, upcoming first; dated packets at `/governance/board-agendas/{yyyy-mm-dd}`)
  - Board of commissioners (`/governance/board`)
  - Budgets & financial reports (`/governance/budgets`)
  - Public records requests (`/governance/public-records`)
- **About Cedar Valley** (`/about`):
  - About us & service area (`/about`)
  - News & notices (`/about/news`, chronological)
  - Careers (`/about/careers`)
  - Contact & hours (`/contact`)
- **Policies & legal**:
  - Accessibility (`/about/accessibility`)
  - Privacy policy (`/about/privacy`)
  - Terms of service (`/about/terms`)

---

### 2. URL & Permalink Scheme

Use one consistent pattern across the entire site:

- **Lowercase, hyphen-separated, plain words:** `/billing/leak-adjustments` and `/rebates/heat-pump`—no underscores, spaces, internal IDs, department prefixes (`dept=elec`), or file extensions (`.aspx`, `.html`).
- **Shallow path depth (2 segments standard, 3 only for dated records):**
  - Standard pages: `/{section}/{page}` (e.g., `/service/start`, `/outages/map`).
  - Chronological archives / annual editions: `/{section}/{collection}/{date-or-year}` (e.g., `/water-quality/reports/{year}`, `/governance/board-agendas/{yyyy-mm-dd}`).
- **Evergreen URL for recurring reports:** `/water-quality/reports` always surfaces the current year's report directly (with older years archived underneath), so bookmarks and printed bill references never go stale when a new edition is published.
- **HTML first, clean filenames for companion PDFs:** Replace versioned PDF links like `/docs/2021_final_v3/water_leak_adj.pdf` with a permanent web page (`/billing/leak-adjustments`) covering eligibility, instructions, and links to any printable form. Store downloadable PDFs without draft labels (`final_v3`), using unversioned names for live forms (`/documents/water-leak-adjustment-form.pdf`) or ISO dates/years for archived records (`/documents/water-quality-report-{year}.pdf`).
- **Query parameters strictly for temporary view state:** Reserve query strings for filters, sorting, search, or map lookup (e.g., `/governance/board-agendas?year=2026`, `/search?q=heat+pump`, `/outages/map?zip=...`), never as permanent page identifiers.
- **Normalization:** Enforce lowercase and one trailing-slash policy (no trailing slash, e.g., `/billing/rates`, redirecting `/billing/rates/` to `/billing/rates`).
- **1:1 breadcrumb and heading alignment:** On multi-level pages (omitted on Home and simple flat utility pages), render location breadcrumbs tied directly to the canonical URL path, matching link labels to destination headings:
  - `/rebates/heat-pump` → `Home / Rebates & savings / Heat pump rebates`
  - `/billing/rates` → `Home / Billing & rates / Rate schedules`
  - `/governance/board-agendas` → `Home / Governance & public records / Board agendas & minutes`
  - Keep any `← Back to search results` link separate from the breadcrumb so it disappears cleanly when a page is opened from a bookmark or shared link. On `/billing/leak-adjustments`, echo legacy phrasing ("water leak adjustment form") in the intro sentence so visitors from old bills immediately confirm they are in the right place.

---

### 3. Handling Cross-Cutting Topics Without Duplication

Every page gets **one canonical parent, one canonical URL, and one editorial owner**. When a task crosses sections, connect pages with **context-matched deep cross-links** rather than cloned copies:

#### Example: Homeowner applying for a heat-pump rebate AND checking electric time-of-use rates
- **Canonical homes:**
  - Rebate: `/rebates/heat-pump` (owned under `Rebates & savings`)
  - Rate schedule: `/billing/rates` with a stable anchor `#electric-time-of-use` (owned under `Billing & rates`)
- **No copied tables or second rebate page:** Do not duplicate `/rebates/heat-pump` inside `/billing`, and do not paste time-of-use pricing tables into `/rebates/heat-pump` where they will drift out of sync whenever rates change.
- **Forward deep cross-link (in context):** On `/rebates/heat-pump`, keep a concise **"Before you apply / Related costs"** callout—visually separated from the local `Rebates & savings` sibling links—that points directly to `/billing/rates#electric-time-of-use` (*"Check electric time-of-use rates to see how off-peak heating affects your bill"*), alongside the next-step link to `/rebates/apply`.
- **Reciprocal cross-link:** Inside `/billing/rates#electric-time-of-use`, include a one-line link back to `/rebates/heat-pump` for customers pairing a rate change with an equipment upgrade.
- **Unchanging breadcrumbs:** Clicking from `/rebates/heat-pump` to `/billing/rates#electric-time-of-use` keeps the destination breadcrumb at `Home / Billing & rates / Rate schedules`—never a session path—so shared links and bookmarks always show the page's real home.
- **Shared application rules live once:** Eligibility checklists, receipt rules, and status lookup sit on `/rebates/apply` and are linked from every rebate page instead of repeated verbatim.

#### Other cross-cutting patterns on this site
- **Commercial / builder entry hub (`/business`):** Serves as a concise starting page for businesses and contractors, holding business-only topics (`/business/commercial-hookups`, `/business/contractor-specs`) while linking out to shared canonical pages (`/billing/pay`, `/billing/rates#commercial`, `/outages/map`, `/service/rules`).
- **Leak adjustments across Billing and Water:** Canonical home is `/billing/leak-adjustments` (since requesting a bill credit is a billing task), with a cross-link from `/water-quality/advisories` and `/rebates/water-conservation` for residents investigating unexpected usage or leaks.

---

### 4. Migration Redirect & Alias Strategy

#### Step 1: Build a complete legacy inventory before cutover
Export every active URL—including **full query strings**, not just base paths—from:
- Web server and CMS access logs (capturing `/portal.aspx?dept=...&cat=...&id=...` combinations).
- The legacy CMS database mapping each `(dept, cat, id)` tuple to its real page title and content.
- Search console and analytics landing-page reports.
- Every printed asset: monthly bill templates, envelope inserts, door hangers, fridge magnets, QR codes, automated email/SMS alerts, and partner agency links.

#### Step 2: Map 1-to-1 single-hop `301` permanent redirects
Because the legacy CMS serves unrelated pages from the same `/portal.aspx` path, redirect rules **must match query parameters (`dept`, `cat`, `id`) explicitly**. Always point old URLs directly to their final canonical destination—**never chain redirects** (`A → B → C`), and **never bulk-redirect** unmatched pages to the homepage.

| Legacy URL / pattern | Redirect action | Target / handling |
| --- | --- | --- |
| `/portal.aspx?dept=elec&cat=42&id=918` | `301` single-hop | Look up exact title/content in the legacy CMS export first, then map directly to its matching canonical page (e.g., `/billing/rates#electric-time-of-use` or `/rebates/heat-pump`—do not guess by ID alone). |
| `/docs/2021_final_v3/water_leak_adj.pdf` | `301` single-hop | `/billing/leak-adjustments` (so old links land on current rules and the latest downloadable form instead of a stale 2021 PDF; confirm first that no automated partner script requires a raw PDF response). |
| Legacy outage map URLs / bookmarks | `301` single-hop | `/outages/map` |
| Legacy payment portal bookmarks | `301` single-hop | `/billing/pay` |
| Legacy "latest water report" bookmarks | `301` single-hop | `/water-quality/reports` |
| Legacy year-specific water report PDFs | `301` single-hop | `/water-quality/reports/{year}` (preserves historical accuracy) |
| Legacy trailing-slash or mixed-case variants | `301` single-hop | Lowercase, no-trailing-slash canonical URL |
| Retired `/portal.aspx` IDs with no equivalent | `404` or `410` | Custom helpful error page showing links to the 5 primary sections, `Pay bill`, `Report outage`, and a search box |

*(Note: verify fragment retention when redirecting directly to anchored sections like `/billing/rates#electric-time-of-use` during staging tests.)*

#### Step 3: Reserve short permanent aliases for printed bills and mailers
For physical materials going forward, print concise vanity paths that issue a **single-hop `301`** directly to evergreen canonical URLs (do not route legacy CMS redirects through these aliases, to avoid chains):

- `/pay` → `/billing/pay`
- `/outage` → `/outages` *(lands on the hub with prominent links to both `Outage map` and `Report an outage`)*
- `/water-report` → `/water-quality/reports` *(always resolves to the latest annual report without reprinting bills each year)*
- `/leak` → `/billing/leak-adjustments`
- `/rebates` *(already canonical and short enough to print directly)*

**Retention rule:** Keep every redirect referenced on printed bills, brochures, magnets, QR codes, or partner websites active **indefinitely**. Update all internal links, navigation menus, XML sitemaps, canonical references, and email/SMS templates to the new URLs on launch day so internal clicks never hit a redirect hop.

#### Step 4: Verify before and after launch
- **Pre-launch:** Crawl every row in the redirect map (testing exact query-string pairs, trailing slashes, uppercase paths, and `#` anchors) to verify single-hop `301` status and non-error destinations.
- **Post-launch:** Watch server logs closely through the first few billing cycles for unexpected `404` hits on old `/portal.aspx` IDs or `/docs/` PDFs, and add exact 1-to-1 `301` mappings right away for any missed bookmarks.

---

### 5. Borderline Placements & Lightweight Pre-Launch Check

Before finalizing the build, review existing site-search logs, zero-result queries, top exit pages, and call-center questions, then resolve two genuine grouping ambiguities with a quick **tree test** using neutral task prompts (avoiding contested menu words in the prompt):

1. **Water leak adjustments:** Check whether residents look first under **Billing & rates** (requesting a bill credit) or **Water quality** (handling a water issue). Keep it in whichever parent performs clearly better and cross-link from the other.
2. **Commercial hookups visibility:** Confirm whether commercial builders and property managers find **Business & builders** easily in the footer, or whether **Start & stop service** needs a brief inline pointer to `/business/commercial-hookups` for non-residential requests.

Example tree-test tasks: *"A broken pipe raised your water bill—find how to request a credit"*, *"Check the agenda for the next board meeting"*, and *"See if a heat pump qualifies for a rebate and compare evening electric rates."* Use a clear go/no-go rule (for example, promoting a cross-link or adjusting a label wherever first-click paths split heavily) before launch. If several other legacy policies remain hard to group after reviewing logs, run a short open **card sort** first—without reusing contested item titles as category labels.
