To move WKRV from a flat feed and show list to a genuinely browsable 12-year archive (illustrative scale: ~10k–20k audio items across daily news, 9 podcasts, live studio sessions, and multi-part investigations), separate **where an item lives** (one canonical record) from **all the ways listeners discover it** (entry points, orthogonal facets, and curated containers).

---

### 1. Core Content Model (Prerequisite for Clean Browse)

Model every playable release as a single **`AudioItem`** with orthogonal metadata rather than stuffing everything into "shows":

- **`AudioItem`** (canonical, playable): daily news segment, podcast episode, investigative installment, or live studio session.
- **`Collection`** (grouping container, non-playable): the 9 original podcasts, daily news program(s), live-session series, multi-part investigative series, and curated editor playlists.
- **`Segment` / `Track`** (child records anchored by timestamp `#t=mm:ss`, *not* separate standalone URLs unless republished): individual songs inside a live session, or individual interview segments inside a multi-topic broadcast/podcast. Searching matches child timestamps and jumps straight into the parent player.

---

### 2. Top-Level Browse Entry Points

Replace the single feed + show dropdown with **5 persistent global browse destinations** plus a **global search bar** and **persistent mini-player**. Each matches a distinct listener mental model:

| Nav Entry Point | Purpose & Target Listener | What Lives Here |
| --- | --- | --- |
| **Explore Archive** *(default faceted hub)* | Task-oriented searchers & researchers ("20-min Great Lakes shipping stories", "interviews about housing") | Live search, pre-built quick-filter chips (e.g., *Under 20 min*, *Interviews*, *Live Folk*, *Award Winners*), full multi-facet browser, and active result count. |
| **Shows & Podcasts** | Returning fans & known-item browsers | Grid of the **9 original podcasts**, daily news flagships, and the live studio sessions umbrella—showing status (*Active* vs. *Archive/Complete*), cadence, and episode count. |
| **Topics & Regions** | Subject-led explorers & journalists | Structured index of top-level topics (Housing, Environment & Water, Shipping & Trade, Civic Policy, Arts & Culture, etc.) paired with a **Great Lakes Region index** (basin-wide, individual lakes, key cities/states). |
| **Investigations** | Deep-dive listeners looking for narrative arcs | Curated cards for every multi-part investigative series showing part count, publication span, completion/update status, and *Part 1* entry action. |
| **Live Music** | Music fans who don't want news facets cluttering discovery | Dedicated music-first view of studio sessions with genre pills, artist A–Z, year strip, and featured session sets. |

**Supplementary entry points on the Archive landing page (below the fold):**
- **Browse by Time / Year Strip** (12-year horizontal timeline from earliest archive year—e.g., `2015`—to `2026`, showing volume bars so listeners immediately spot gaps and peaks).
- **Curated Starting Points** (editorial collections that bridge formats, e.g., *Essential Great Lakes Reporting*, *Most-Requested Live Sessions*).

**Global utility navigation:** `Search` (with live typeahead grouped by *Episodes*, *Shows/Series*, *Topics*, *People/Artists*, and *Live Tracks*), `Saved / Queue`, and `Archive A–Z` (footer).

---

### 3. Multi-Attribute Facets & Boolean Logic

#### Core Combination Rule
- **AND across different facets** (every facet you touch narrows the pool).
- **OR within a facet by default** *only where values are mutually exclusive or alternative choices* (e.g., `2022` OR `2023`, `15–30 min` OR `30–60 min`).
- **Strictly conjunctive (AND-within)** *only for non-exclusive co-occurring attributes and extras*, where selecting two values clearly means "has both."

#### Facet Specification

| Facet Group | Visibility | Cardinality & Example Values | Within-Facet Logic | Why |
| --- | --- | --- | --- | --- |
| **Audio Type** *(program container)* | Always visible | Multi-select: `Daily News Segment`, `Podcast Episode`, `Investigative Series Part`, `Live Studio Session` | **OR** *(default)* | An item has one primary container type; picking two broadens ("news or podcasts"). |
| **Topic** *(controlled hierarchy, 2 levels max)* | Always visible | Hierarchical multi-select: e.g., `Housing` (↳ `Affordability`, `Zoning`, `Tenants`), `Economy & Trade` (↳ `Shipping & Maritime`, `Manufacturing`), `Environment` (↳ `Water Quality`, `Invasive Species`) | **OR** *(default)*, optional **"Match all"** toggle | Selecting `Housing` + `Zoning` shouldn't break, and casual users expect parent expansion (`Housing` includes children). Researchers can toggle `Match all` for intersections like `Housing` AND `Climate`. |
| **Region / Place** *(decoupled from Topic)* | Always visible | Hierarchical multi-select: `Great Lakes (All)` (↳ `Lake Superior`, `Michigan`, `Huron`, `Erie`, `Ontario`), states/provinces, metro areas | **OR** *(default)* | Keeps geography orthogonal to subject so "Great Lakes" never pollutes the topic list. |
| **Air Date / Year** | Always visible | Year checkboxes (`2026`…`2015`) + quick presets (`Past year`, `2020–2023`, etc.) + custom date range | **OR** *(years)*; single inclusive window for custom range | Each item has one original air date; AND across years would always return zero. |
| **Duration** | Always visible | Mutually exclusive listening buckets: `< 5 min`, `5–15 min`, `15–30 min`, `30–60 min`, `60+ min` (optional exact min/max slider inside expander) | **OR** | Buckets are mutually exclusive; `15–30 min` captures "20-minute stories" cleanly without brittle exact-minute matching. |
| **Show / Series** | Always visible | Multi-select: the 9 podcasts, daily news program, session brand, active/archived investigations | **OR** | Listeners cross-compare shows or filter to a subset; AND would yield zero except for rare co-productions. |
| **Music Genre** *(conditional)* | Shown when `Audio Type = Live Studio Session` or inside *Live Music* hub *(collapsed otherwise)* | Hierarchical multi-select: `Folk` (↳ `Indie Folk`, `Traditional`, `Americana`), `Blues`, `Jazz`, `Rock`, `Classical`, `Hip-Hop` | **OR** | Keeps 20+ music tags from cluttering news discovery. Selecting `Folk` includes its subgenres. |
| **Contains / Format Elements** | Always visible *(compact)* | Multi-select: `Interview`, `Reported Feature`, `Panel / Roundtable`, `Commentary / Essay`, `Field Recording`, `Archival Audio`, `Live Performance`, `Q&A / Call-in` | **Strictly AND** *(labeled: "Must include all")* | Solves *"episodes with interviews about housing"* cleanly without duplicating Audio Types. Selecting `Interview` + `Archival Audio` narrows to episodes containing **both**. |
| **Extras & Accessibility** | Collapsed expander / compact row | Multi-select: `Full Transcript`, `Primary Docs / FOIA`, `Setlist & Credits`, `Photos / Video`, `Spanish / Bilingual`, `Has Follow-Up Update` | **Strictly AND** *(labeled: "Must have all")* | Selecting `Full Transcript` + `Primary Docs` must narrow to items offering **both**; OR would wrongly expand results. |
| **Micro-Tags** *(editorial campaign tags, e.g., `lead-pipes`, `zoning-reform`, `great-lakes-compact`)* | Collapsed *"More tags"* / clickable chips on item pages | Controlled flat vocabulary (curated, capped; not free-form reporter hashtags) | **Strictly AND** *(labeled: "Match all tags")* | Cross-cutting micro-tags exist specifically to intersect sub-themes below the formal 2-level Topic tree. |
| **People & Guests** *(Hosts, Interviewees, Reporters, Artists)* | Searchable picker in *"More filters"* | Multi-select with role qualifiers (`as interviewee`, `as host`, `as performer`) | **AND** *(default, "Appearing together")* with explicit **"Any selected"** switch | Defaulting to co-appearance finds joint conversations/collaborations; one-click switch handles *"interviews with X or Y."* |

#### Expressing Boolean Logic & Preventing Dead Ends
- **Explicit grammar in the active filter bar** (never silent math):
  - OR-within renders grouped chips: `Year: 2022 or 2023`
  - AND-across separates groups with `·` or `AND`: `Topic: Housing · Contains: Interview · Extras: Transcript + Primary Docs`
  - Strictly conjunctive groups use **`+`** (`Contains: Interview + Archival Audio`) so listeners immediately see the difference between *either* and *both*.
- **Zero-result prevention:** Display live faceted counts next to every option (calculated *with* current other filters applied—multi-select OR facets compute counts excluding their own selection so listeners can see what adding a sibling value yields). Disable `0`-count options inside strictly conjunctive groups instead of letting users click into dead ends, while keeping them visible with a faint `0` so they understand why it's unavailable.
- **Zero-result recovery:** If a manual query + filters hits zero, list the exact **one-click relaxation options** (e.g., *"Widen Duration from `15–30 min` to `Any` (+14 results)"*, *"Remove `Archival Audio` (+38 results)"*).
- **Sorting:** Default `Most relevant` when a keyword query is active; `Newest first` when browsing with filters only. Offer `Oldest first` (crucial for tracing multi-year stories chronologically), `Shortest first`, `Longest first`, and `Series order` (automatically surfaced when a single podcast or investigation is selected).
- **Filter state in URL query parameters:** Mirror browse state cleanly in non-indexed params for shareable links (e.g., `/explore?type=live-session&genre=folk&year=2023&contains=interview+archival&sort=newest`). Repeat or `+`-delimit conjunctive tags cleanly (`contains=interview+archival` vs. `year=2022,2023`—explicit delimiter rules documented internally so OR vs. AND never blurs).

---

### 4. Handling Multi-Belonging Without Duplicate URLs

An episode that belongs to *both* one of the 9 podcasts *and* a multi-part investigative series (plus 3 topics and a region) must exist at **exactly one canonical URL**.

#### Canonical URL Scheme (Flat, Entity-Scoped)
Put **no show, topic, or series slug** inside an episode's URL:

| Entity | Canonical URL | Notes |
| --- | --- | --- |
| Every `AudioItem` | `/listen/{opaque-id}-{slug}` *(e.g., `/listen/8412-empty-lots-lake-erie`)* | Permanent even if a show rebrands, an episode joins a later investigation, or topics are reorganized. `{opaque-id}` guarantees uniqueness and clean slug renames via 301. |
| Podcast / Show | `/shows/{show-slug}` | Landing hub + episode archive scoped to that show. |
| Investigative Series | `/investigations/{series-slug}` | Dedicated ordered reading/listening path across all parts (even across multiple shows). |
| Curated Topic / Region Hub | `/topics/{topic-slug}`, `/regions/{region-slug}` | Editorial landing pages (indexable), backed by the same underlying facets. |
| People / Artist | `/people/{person-slug}` | Bio + unified appearances across news, podcasts, and sessions. |
| Segment / Track Jump | `/listen/{id}-{slug}#t=04:32` | Same URL with time-fragment anchor—zero extra pages created. |

*Never mint* `/shows/dockside/episodes/8412-...` **and** `/investigations/housing-crisis/part-3` as separate pages.

#### Data & Publishing Rules for Multi-Belonging
1. **One `primary_collection` + `0..N` `secondary_memberships`:**
   - The podcast where it originally aired is `primary_collection` (governs default attribution, rights, default `BreadcrumbList`, and fallback context for direct search/social arrivals).
   - The investigative series (e.g., *Locked Out: Great Lakes Housing*) is a `secondary_membership` carrying ordered position (`part_number: 3 of 6`, `series_role: "Installment"`).
   - Topics, Regions, Micro-tags, and Editor Playlists are pure `M:N` taxonomy references.
2. **True feed cross-posts ("feed drops"):** If Podcast B re-airs Podcast A's episode in its RSS feed, **do not ingest a second archive record**. Keep one `AudioItem` (`primary_collection = Podcast A`) and attach a `republished_in` relation (`collection = Podcast B, air_date = ...`) that renders Podcast B's episode list entry pointing to the same canonical `/listen/...` URL with a subtle label: *"Originally aired on [Podcast A]."*
3. **Strict deduplication in browse & search:** Group/index by `audio_item_id`, so a cross-listed episode appears **once** in results—even when the listener picks both `Show: Podcast A` and `Audio Type: Investigative Series Part`—wearing a compact secondary badge (`Also in: Locked Out · Part 3 of 6`).
4. **Search-engine & sharing hygiene:**
   - Every `/listen/{id}-{slug}` emits `<link rel="canonical" href="https://wkrv.org/listen/{id}-{slug}">` (self-referencing).
   - Arbitrary filter combinations on `/explore?...` are `noindex, follow` (with canonical pointing to `/explore` or the matching curated hub), preventing faceted crawl bloat.
   - Legacy URLs (e.g., old `/shows/{show}/{slug}`) `301`-redirect permanently to `/listen/{id}-{slug}`.
   - XML sitemaps list each canonical `/listen/...` URL **exactly once**.
   - Emit structured data (`PodcastEpisode` / `RadioEpisode` / `MusicRecording` nested in `AudioObject`) with a single `url`, `partOfSeries` (primary show), `isPartOf` (investigation collection), and `about` (topics/places array)—machines understand both memberships cleanly.
5. **Preserving navigation context without polluting URLs:**
   - When a listener clicks the episode from `/investigations/locked-out`, store the *arrival context* in client-side router/session state (`history.state` / `sessionStorage`)—keeping the address bar pure at `/listen/8412-empty-lots-lake-erie`.
   - Tradeoff note: if deep-linked tabs/reloads must preserve the arrival series, use a transient non-canonical query param (`?ctx=locked-out`), set `rel="canonical"` to the bare URL, and strip `?ctx=` in the **Copy Link / Share** action so users pass around clean canonical links.

---

### 5. Wayfinding Cues for Deep Archive Exploration

Listeners diving 4–5 clicks deep into a 12-year archive lose orientation in four places: **where they are in the site**, **why they're seeing this result set**, **how old/authoritative an item is**, and **where their click-through leads next**.

| Layer | Wayfinding Cues |
| --- | --- |
| **Global Shell** | Highlighted active top nav item; **persistent bottom mini-player** showing title, source badge, elapsed/total time, and a direct *"Open episode page"* link so listeners can keep browsing freely without losing what's playing. |
| **Filtered Browse View** | Result header displaying **count + date span** (e.g., *"27 items · 2016–2025"*); grouped active-filter chips visibly distinguishing OR (`or`) vs. AND (`+`, `·`); `Clear all` + `Copy link to this view`; consistent **card anatomy** with a non-color-only type badge (`Daily News`, `Podcast`, `Investigation`, `Live Session`), original air date, duration, `Transcript` icon, and optional `Also in:` secondary pill. |
| **Deep Archive Item Page** | **Context-aware breadcrumb** reflecting how the listener arrived (falls back to `primary_collection` on direct entry) + a **Membership Switcher** strip (*"Part of 2 collections: [Podcast] · [Investigation]"*); **Prominent Temporal Badge** (*"Originally aired Oct 14, 2018 · 8 years ago"*) with an amber/neutral **Archive Notice & Follow-Up Banner** whenever a newer update exists; **Interactive Position Indicator** (stepper for *Part 3 of 6*, episode number for podcasts, or clickable timestamped tracklist/chapters synced with the player); **Transcript Follow-Along** with highlighted active cue. |
| **Return & Lateral Movement** | **"Back to your results (Item 4 of 27)"** sticky return bar that restores exact filter state, sort order, and scroll position; **Dual-path Prev/Next** (*Next in Locked Out: Part 4* plus quiet secondary link *Next in Podcast Name*); **"Related across the archive"** grouped by *Same Topic*, *Same Region*, and *Newer Reporting* (preventing rabbit-hole drift into stale news); collapsible **Recently Played / Viewed** rail for retracing steps. |

#### Deep Archive Episode Page (Layout Sketch)
```text
[← Back to filtered results: 4 of 27  ("Housing · Interview")]   [Save] [Share*]
Home  ›  Investigations  ›  Locked Out: Great Lakes Housing  ›  Part 3 of 6

[INVESTIGATION · PODCAST]   [ARCHIVED · Oct 14, 2018 · 8 yrs ago]   [22 min]
Empty Lots on Lake Erie: Why Zoning Blocked 400 Units
──────────────────────────────────────────────────────────────────────────
ⓘ Update available: WKRV revisited this ordinance in 2024 → [Listen (14 min)]
──────────────────────────────────────────────────────────────────────────
Part of 2 collections:
  ● Locked Out: Great Lakes Housing (Part 3 of 6)   ← active navigation trail
  ○ Harborline Podcast (Season 4, Ep. 12 — Primary home)

[ ▶ Play 00:00 ━━━━━━━━━━━━━━●━━━━━━━━ 22:14 ]  [1x] [Jump to: 04:32 Interview]

Series Progress:  [1]──[2]──(● 3)──[4]──[5]──[6]   [← Prev: Part 2 | Next: Part 4 →]
Also in Harborline Podcast:                        [← Ep. 11 | Ep. 13 →]

Chapters / Transcript   |   Topics: Housing, Zoning   |   Region: Lake Erie
Contains: Interview + Field Recording   |   Extras: Full Transcript + FOIA Docs
──────────────────────────────────────────────────────────────────────────
*Share copies clean canonical URL: /listen/8412-empty-lots-lake-erie
```

---

### 6. Walkthrough: Target Listener Scenarios

| Listener Request | Entry Point & Selections | Effective Query Logic | Result & Wayfinding Behavior |
| --- | --- | --- | --- |
| **"20-minute Great Lakes shipping stories"** | `Explore Archive` → `Region: Great Lakes (All)` · `Topic: Shipping & Maritime` · `Duration: 15–30 min` · `Audio Type: Daily News Segment or Podcast Episode or Investigative Part` *(optional—excludes music)* | `(Region) AND (Topic) AND (Duration) AND (Type₁ OR Type₂ OR Type₃)` | Returns stories 15–30 min long across the whole basin; sub-lakes (`Lake Superior`, etc.) auto-included. Each card shows exact length (`19 min`, `22 min`) and age; sort switches easily to `Oldest first` or `Newest first`. |
| **"all episodes with interviews about housing"** | `Explore Archive` → `Topic: Housing` · `Contains: Interview` *(optionally `Audio Type: Podcast Episode or Daily News Segment`)* | `Topic: Housing (incl. subtopics) AND Contains: Interview` | Captures podcasts, daily news segments, and investigative parts that feature an interview—even if `Housing` is tagged via subtopic `Zoning` or `Affordability`. Multi-segment episodes with an interview inside jump straight to its `#t=` timestamp. |
| **"live folk sessions from 2023"** | `Live Music` hub *(or `Explore Archive` → `Audio Type: Live Studio Session`)* → unlocks conditional `Music Genre: Folk` · `Year: 2023` | `Type: Live Studio Session AND Genre: Folk (incl. Indie/Trad/Americana) AND Year: 2023` | Music-only facets keep the sidebar clean. Cards display artist, session date, genre, and track count; clicking a session opens its canonical URL with a clickable setlist and audio player. |
| **Episode in both a podcast *and* an investigation** | Arrives via `/investigations/locked-out` → clicks Part 3 | Same canonical `/listen/8412-empty-lots-lake-erie` | Appears **once** in search/facet results with `Also in:` badge. Breadcrumb + Prev/Next track the investigation; secondary link exposes Harborline Ep. 12. Copy Link emits the bare canonical URL. |

---

### 7. Practical Safeguards for a 12-Year Back-Catalog

- **Tiered metadata backfill (don't block launch on perfection):** Guarantee core facets (`Audio Type`, `Show`, `Air Date`, `Duration`) on 100% of items at launch; backfill `Topic`, `Region`, `Contains`, and `Transcript` progressively using existing RSS descriptions, show notes, and transcripts—clearly marking un-tagged legacy items with *"Limited archive metadata · search transcript"* so missing tags don't silently disappear during keyword search.
- **Controlled vocabulary + synonym map:** Map listener terms (`freighters`, `boats`, `port` → `Shipping & Maritime`; `affordable housing`, `rent` → `Housing`; `acoustic`, `singer-songwriter` → `Folk`) inside search and typeahead without multiplying visible facet tags.
- **Historical accuracy:** For older public-affairs segments, display original air date prominently at both card and item level and maintain a lightweight `superseded_by` / `follow_up_of` relation so investigative updates always surface alongside older reporting.
- **Accessible facet & player states:** Make active filter counts, Boolean groups, and disabled `0`-count conjunctive tags screen-reader legible (live region announcing *"Updated: 27 results"*), and preserve keyboard focus when toggling facets or navigating between episode page and persistent mini-player.
