Here is a proposed site architecture, URL scheme, cross-cutting content model, and migration redirect plan for Cedar Valley Water & Power. It replaces org-chart silos (`?dept=elec`) and versioned file folders (`/2021_final_v3/`) with a shallow, task-first structure that keeps high-frequency homeowner actions within one or two clicks.

*(Examples use `cedarvalleywp.org` as an illustrative domain.)*

---

## 1. Shallow, Task-First Site Structure

Organize primary navigation around **what customers come to do**, not internal water vs. electric departments. Limit the main menu to **6 top-level sections**, keeping core pages at depth 1–2 (depth 3 only for individual rate schedules, rebate details, or immutable archives).

### Header Utility Bar & Persistent Actions
* **Conditional alert banner (top edge):** Shown only during active events (major storm outages, boil-water advisories, conservation alerts), linking to the active incident or `/outages/alerts`.
* **Utility bar (secondary links):** `Sign In` (customer portal) · `Contact` · `Language` (e.g., EN / ES) · `Search`.
* **Primary action button (header right):** **Pay Bill** (`/billing/pay`) — always one click away without hunting through dropdowns.
* **Homepage top-task strip:** Four prominent tiles matching the top homeowner bookmarks/tasks: **Pay My Bill**, **Outage Map / Report Outage**, **Water Quality Report**, and **Start / Stop Service**.

### Primary Navigation & Key Second-Level Pages

| Top-Level Section | Root Path | Key Second-Level Pages | Notes |
|---|---|---|---|
| **Outages** | `/outages` | `/outages/map` *(live outage map)*<br>`/outages/report` *(report outage / water break)*<br>`/outages/alerts` *(active advisories, boil-water notices, SMS/email signup)*<br>`/outages/planned` *(scheduled maintenance)*<br>`/outages/safety` *(downed lines, emergencies, 811)* | Unifies electric and water incident reporting so residents don't guess which department owns a notice. |
| **Billing & Rates** | `/billing` | `/billing/pay` *(payment page + vendor handoff/embed)*<br>`/billing/options` *(AutoPay, paperless, budget billing, drop boxes)*<br>`/billing/assistance` *(financial aid, shutoff protection)*<br>`/billing/leak-adjustment` *(eligibility, calculator, form)*<br>`/billing/rates` *(hub for all schedules + bill estimator)* | Third-level schedule pages keep individual tables scannable:<br>• `/billing/rates/electric-time-of-use`<br>• `/billing/rates/electric-standard`<br>• `/billing/rates/water`<br>• `/billing/rates/commercial` |
| **Service & Hookups** | `/service` | `/service/start-stop` *(residential start, stop, transfer)*<br>`/service/commercial-hookups` *(new construction, capacity requests, specs, fees)*<br>`/service/meters` *(reading, access, upgrades)*<br>`/service/construction-standards` *(engineering specs, developer manual)* | Residential start/stop stays one unified task hub (tabs/buttons instead of thin duplicate pages); commercial hookups get their own workflow because the requirements and forms genuinely differ. |
| **Water Quality** | `/water` | `/water/quality` *(evergreen page for the **current** annual CCR)*<br>`/water/testing` *(lead service lines, hardness, sampling)*<br>`/water/sources` *(watershed, treatment, supply)*<br>`/water/conservation` *(outdoor/indoor tips, watering rules)* | Archive lives one level below: `/water/quality/2025`, `/water/quality/2024`, etc. Boil-water advisories link directly to `/outages/alerts#boil-water` rather than duplicating notice pages. |
| **Rebates & Savings** | `/rebates` | `/rebates/heat-pumps`<br>`/rebates/water-efficiency` *(fixtures, smart irrigation, leak monitors)*<br>`/rebates/solar-and-ev` *(net metering, EV chargers, interconnection)*<br>`/rebates/commercial` *(C&I incentives, custom rebates)*<br>`/rebates/apply` *(online intake, status lookup, contractor list)* | Each program page owns its eligibility rules, dollar amounts, and required documentation once. |
| **About & Board** | `/about` | `/about/board` *(upcoming agenda, public comment, meeting schedule, archive)*<br>`/about/financials` *(budgets, audits, rate ordinances)*<br>`/about/public-records` *(FOIA/open-records requests)*<br>`/about/news` *(press releases, public hearings)*<br>`/about/careers`<br>`/about/bids` *(procurement & RFPs)* | Dated meeting packets live at `/about/board/2026-04-14`. Because it is a public utility, keeping Board directly accessible builds transparency without crowding service menus. |

### Footer Structure
* **Quick Tasks:** Pay Bill · Outage Map · Report Outage · Water Quality Report · Start/Stop Service · Rate Schedules *(mirrors top bookmarks for scroll-to-bottom users)*.
* **Governance & Utility:** Board Agendas · Budgets & Audits · Public Records · Careers · Bids & Procurement · News & Notices.
* **Contact & Locations:** 24/7 Emergency Line (clickable `tel:`) · Customer Service phone & hours · Walk-in Payment Center & drop-box locations · Contact form (`/contact`).
* **Safety & Alerts:** Outage & Boil-Water Alert Signup · Downed Line & Water Break Safety · Call Before You Dig (811).
* **Compliance Bar (bottom row):** Accessibility (`/accessibility`) · Privacy Policy (`/privacy`) · Terms of Use (`/terms`) · Nondiscrimination / Title VI (`/nondiscrimination`).

---

## 2. Predictable, Human-Readable URL / Permalink Scheme

### URL Rules
1. **Task nouns/verbs, lowercase, hyphen-separated:** No underscores, spaces, camelCase, or department abbreviations (`dept=elec`, `cat=42`, `id=918`).
2. **No extensions or query strings on canonical pages:** Drop `.aspx`, `.html`, and CMS ID parameters. Reserve query parameters strictly for *non-canonical* UI state (search terms, table filters, sort order) and exclude those parameter variants from indexing.
3. **One trailing-slash and host rule:** Normalize to lowercase, `https://`, single canonical host (e.g., apex `cedarvalleywp.org` or `www.`), and no trailing slash (except root `/`).
4. **HTML first; PDFs second:** Every form, policy, and report gets a canonical HTML landing page containing summary text, eligibility, dates, and a prominent download/print button. This keeps mobile users and screen readers off clunky PDFs and protects links when forms are revised.
5. **Eliminate version noise (`final`, `v3`, upload year) from live URLs:**
   * **Evergreen documents & forms** (replaced in place; revision date shown on the page, not in the URL):
     `/documents/<section>/<slug>.pdf` → e.g., `/documents/billing/water-leak-adjustment-form.pdf`
   * **Immutable legal/historical records** (never overwritten once published; year belongs in the path):
     `/documents/<section>/<yyyy>/<slug>.pdf` → e.g., `/documents/water/2025/water-quality-report.pdf`, `/documents/board/2026/2026-04-14-agenda.pdf`
6. **Keep high-bookmark URLs on Cedar Valley's own domain:** Even if the payment processor or outage map runs on a third-party SaaS vendor, homeowners should bookmark `cedarvalleywp.org/billing/pay` and `cedarvalleywp.org/outages/map`. Use that page as an embed wrapper or branded launchpad so a future vendor swap never breaks customer bookmarks.

### Legacy-to-New Mapping Examples

| Item | Legacy Pattern (Example) | New Canonical URL | Print / Short Alias |
|---|---|---|---|
| Payment page | `/portal.aspx?dept=all&cat=1&id=12` | `/billing/pay` | `/pay` |
| Outage map | `/portal.aspx?dept=elec&cat=9&id=104` | `/outages/map` | `/map` *(or `/outages`)* |
| Report outage | `/portal.aspx?dept=elec&cat=9&id=105` | `/outages/report` | `/report` |
| Current water quality report | `/docs/2025_final/CCR_water_v2.pdf` | `/water/quality` *(HTML + current PDF)* | `/ccr` or `/water-quality` |
| Archived 2025 water quality report | `/docs/2025_final/CCR_water_v2.pdf` *(once superseded)* | `/water/quality/2025` *(PDF: `/documents/water/2025/water-quality-report.pdf`)* | — |
| Water leak adjustment | `/docs/2021_final_v3/water_leak_adj.pdf` | `/billing/leak-adjustment` *(PDF: `/documents/billing/water-leak-adjustment-form.pdf`)* | `/leak` |
| Electric time-of-use rates | `/portal.aspx?dept=elec&cat=42&id=918` | `/billing/rates/electric-time-of-use` | `/tou` *(or `/rates`)* |
| Heat-pump rebate | `/portal.aspx?dept=elec&cat=18&id=412` | `/rebates/heat-pumps` | `/heat-pump` |
| Start / stop service | `/portal.aspx?dept=cs&cat=3&id=55` | `/service/start-stop` | `/start-stop` |
| Commercial hookups | `/portal.aspx?dept=eng&cat=7&id=301` | `/service/commercial-hookups` | `/hookups` |
| Board agendas hub | `/portal.aspx?dept=admin&cat=20&id=800` | `/about/board` *(meeting: `/about/board/2026-04-14`)* | `/board` |

---

## 3. Handling Cross-Cutting Topics Without Duplicating Pages

**Governing rule:** *One canonical home per piece of information; many discovery paths.* Duplicating a page under both `/rebates/` and `/billing/` or splitting identical content into `/residential/` and `/commercial/` silos creates drifting dollar figures, broken updates, and split search rankings.

### Worked Example: Heat-Pump Rebate + Electric Time-of-Use (TOU) Rates
A homeowner researching a heat pump needs both the **rebate application** and the **electric TOU rate** without hunting across silos or reading two stale copies of either rule:

1. **Assign one canonical owner to each topic based on primary user task:**
   * Heat-pump rebate lives **only** at `/rebates/heat-pumps` *(owner: Conservation/Rebates team)*.
   * Electric TOU rate lives **only** at `/billing/rates/electric-time-of-use` *(owner: Rates/Billing team)*.
2. **Pull live shared facts via reusable CMS blocks (not copy-paste):**
   * Store TOU peak/off-peak hours, ¢/kWh prices, and effective dates as a **structured data record** (or reusable content snippet).
   * Embed a compact *"Pairing with Time-of-Use Rates"* callout on `/rebates/heat-pumps` that renders that single source of truth (peak window + summary rate + button to view full schedule & bill calculator at `/billing/rates/electric-time-of-use`). When the board approves a new rate, updating the single record updates both pages simultaneously.
3. **Add reciprocal, task-sequenced links ("Before you apply" / "Save more with this rate"):**
   * On `/rebates/heat-pumps`, present a 3-step inline path: **1. Check rebate eligibility** → **2. Check TOU rate savings** (`/billing/rates/electric-time-of-use`) → **3. Apply** (`/rebates/apply?program=heat-pump`, with canonical pointing back to `/rebates/apply` if URL stays shared).
   * On `/billing/rates/electric-time-of-use`, add a *"Rebates that pair well with TOU"* strip linking directly to `/rebates/heat-pumps` and `/rebates/solar-and-ev`.
4. **Use taxonomy tags—not extra folders—for multi-angle discovery:**
   * Tag every page with four lightweight facets in the CMS:
     * **Utility:** `electric` | `water` | `both`
     * **Audience:** `residential` | `commercial` | `developer`
     * **Topic:** `rebates` | `rates` | `billing` | `outages` | `quality` | `efficiency`
     * **Action:** `pay` | `apply` | `report` | `lookup`
   * Filterable hub pages (`/rebates`, `/billing/rates`) and site search surface the exact same canonical URL when someone filters by *Electric + Residential*, *Efficiency*, or searches *"heat pump rate."*

### Other Cross-Cutting Patterns
* **High-bill homeowner:** `/billing/options` ("Why is my bill high?") links out to `/billing/leak-adjustment`, `/billing/rates/water`, and `/rebates/water-efficiency`—never re-hosting those forms.
* **Commercial developer:** `/service/commercial-hookups` embeds a *"Related requirements"* card linking to `/billing/rates/commercial` and `/rebates/commercial`.
* **Editorial safeguard:** Enforce `rel="canonical"` automatically on every page, require a single designated content owner per URL, and block publishing pages with duplicate titles/H1s unless explicitly marked as a dated archive record.

---

## 4. Migration Redirect & Alias Strategy (Bookmarks & Printed Bill Links)

### Status Code Policy
| Case | HTTP Status | Reason |
|---|---|---|
| Retired legacy CMS URLs & old versioned PDFs | **301 Moved Permanently** *(or 308 if preserving POST)* | Updates search indexes and browser bookmark caches permanently; transfers SEO value. |
| Evergreen living hubs (`/water/quality`, `/billing/pay`, `/outages/map`) | **200 OK** (served directly) | Best bookmark experience—no redirect hop at all; content rotates underneath when annual reports or vendors change. |
| Printed-bill short vanity URLs & QR codes (`/pay`, `/ccr`, `/leak`) | **302 / 307** *(if target may evolve or hands off to a third-party processor)*, or **301** *(if mapping permanently to an evergreen on-domain page like `/billing/pay`)* | Prefer **301** to Cedar Valley's *evergreen on-domain page* (so the destination never changes even if the underlying vendor does), reserving **302/307** only for temporary campaigns or direct third-party URL redirects whose target can change without browsers caching the old vendor link. |

*(Enforce **single-hop redirects only**: map `legacy -> final canonical`, never `legacy -> vanity -> canonical`.)*

### Handling Each Legacy URL Class

1. **Legacy query-string URLs (`/portal.aspx?dept=elec&cat=42&id=918`)**
   * **Important constraint:** Basic static redirect files ignore query strings. Configure redirects at the **CDN/edge layer or web server** (e.g., Nginx `map`, IIS URL Rewrite, Cloudflare Workers/Rules) to inspect both path and query parameters.
   * **Normalize before matching:** Lowercase paths and handle arbitrary parameter ordering (so `?id=918&dept=elec&cat=42` matches the same rule as `?dept=elec&cat=42&id=918`).
   * **Tiered fallback map (no blanket homepage dumps):**
     1. Exact match on `(dept, cat, id)` → exact new page (e.g., `/billing/rates/electric-time-of-use`).
     2. Category fallback on `(dept, cat)` → closest parent hub (e.g., `dept=elec&cat=42` → `/billing/rates`).
     3. Department fallback on `dept` → relevant section (e.g., `dept=water` → `/water`), never silently sending users to `/` unless no mapping exists.

2. **Legacy versioned PDFs (`/docs/2021_final_v3/water_leak_adj.pdf`)**
   * **Living forms & policies:** 301-redirect the old PDF straight to the **canonical HTML landing page** (`/billing/leak-adjustment`), not to the raw replacement PDF. Users get current eligibility rules, an online option, and a prominent button to download the latest form—preventing anyone from submitting an outdated 2021 form.
   * **Historical statutory records (past CCRs, signed board packets):** 301-redirect to the corresponding **archived HTML page** or immutable archived PDF path (`/documents/water/2021/water-quality-report.pdf`) if an external citation expects a direct PDF download.
   * Remove legacy `/docs/...` URLs from XML sitemaps and allow 301s to flush old PDFs out of search results.

3. **Printed bills, QR codes, door hangers, magnets, and IVR scripts**
   * **Pre-launch physical audit:** Inventory URLs and QR codes printed on current billing statements, shutoff/late notices, welcome packets, fridge magnets, truck decals, and phone-tree scripts.
   * **Commit to permanent vanity aliases:** Route short printed slugs (`/pay`, `/outages`, `/ccr`, `/water-quality`, `/leak`, `/rates`, `/board`) at the edge layer with clean, single-hop mappings to the evergreen on-domain pages.
   * **Do not append tracking params to redirected bookmarks** (avoid `?moved=1` or UTM strings on redirects, or users re-bookmark noisy URLs). Instead, update the *next* printed bill cycle with the short clean URLs (e.g., `cedarvalleywp.org/pay`) so paper mail becomes redesign-proof.

4. **High-bookmark vendor portals (payment & outage map)**
   * Coordinate with payment and OMS (Outage Management System) vendors so existing third-party bookmark domains (if customers bookmarked e.g. `pay.cedarvalleywp.org` or `outages.cedarvalleywp.org`) either remain active or redirect cleanly via TLS-valid DNS/reverse-proxy rules without certificate warnings.

### Verification, Monitoring & Retention
* **Use 18–24 months of log & analytics data** (not just 90 days) to build the priority redirect list—utility traffic is strongly seasonal (summer peak TOU, winter storm outages, and annual CCR releases). Export top direct-entry landing pages, search-console URLs, `.pdf` hits, and customer-service-cited links.
* **Automate pre-launch testing:** Maintain the redirect table in version control (CSV/JSON compiled to edge config) and run an automated HTTP test suite against staging verifying: status code = `301`/`302`, `Location` header matches canonical URL, **1 hop max**, final page returns `200`, mixed-case paths work, and reordered query strings resolve.
* **Build a task-first custom 404 page:** For truly unmapped legacy URLs, display a clean search box and one-click buttons for **Pay Bill**, **Outage Map**, **Report Outage**, **Water Quality Report**, and **Start/Stop Service**—never a dead-end error page.
* **Post-launch triage & retention:**
  * Review 404 logs **daily** during Week 1, **weekly** during Month 1, and **quarterly** thereafter, adding missing 301s as long-tail bookmarks appear.
  * Keep standard legacy redirects active for **at least 3–5 years**; keep **printed-bill, short vanity, and CCR/regulatory redirects permanent** (customers frequently pull archived bills and state/federal notices link to old CCR URLs for years). Because the redirect table lives in version-controlled edge config rather than inside the CMS, future redesigns will inherit it automatically.
