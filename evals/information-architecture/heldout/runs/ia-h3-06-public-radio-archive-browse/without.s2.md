To make 12 years of WKRV audio genuinely discoverable without forcing listeners to know a show name or date, the archive architecture separates **four orthogonal dimensions** that are currently collapsed into a single chronological feed:

1. **Container (`Collection` / `Show` / `Series`)** — *Where it lives* (one of the 9 podcasts, daily news program, studio session catalog, or investigative series).
2. **Editorial & Audio Form (`Form` / `Includes`)** — *What kind of listening experience it is* (reported feature, interview, live set, panel, documentary—plus technical flags like transcript or chapter markers).
3. **Subject & Place (`Topic` / `Genre` / `Region` / `People`)** — *What it is about and who is in it*.
4. **Time & Length (`Air Date` / `Duration`)** — *When it aired and how long it takes to listen*.

---

## 1. Top-Level Browse Entry Points

Keep the global navigation header capped at **6 browse links + a persistent Search bar** (plus a utility `On Air` link). Every specialized hub is a curated lens over the **same underlying catalog and canonical audio items**, not a siloed database.

| Entry Point | Route | Primary Listener Intent | What It Leads With |
| :--- | :--- | :--- | :--- |
| **Explore Archive** | `/browse` | Cross-format, multi-constraint discovery (*"20-min Great Lakes shipping"*, *"housing interviews"*) | Unified faceted browser, instant query chips, 12-year volume sparkline, and **starter-intent links** (*15–30 min stories*, *Interviews*, *Award-winning investigations*, *Most-revisited classics*). |
| **Daily News** | `/news` *(lens over `/browse?collection=daily-news`)* | Scanning or slicing thousands of short daily segments by date, beat, or geography | Reverse-chronological-by-day strip paired with compact `Topic`, `Region`, and `Year` filters so short news clips never drown out podcasts or music inside default browses. |
| **Shows & Podcasts** | `/shows` | Following or exploring the 9 original podcasts (and flagship news programs) | Show cards showing cadence, host, **Active / Concluded** status, season structure, total episodes, and signature entry points (*"Start here"*). |
| **Investigations** | `/investigations` | Bingeing or studying multi-part reporting sequentially | Curated series cards with part count, publication span, completion status, topic tags, and a direct `Start Part 1` CTA—**even when parts originally aired inside a podcast**. |
| **Music Sessions** | `/music` | Discovering live studio recordings by sound, artist, or era (*"live folk sessions from 2023"*) | Genre tiles, artist A–Z index, year bar, and session-format pills (`Solo`, `Full Band`, `Acoustic`, `Video Available`)—isolating music listeners from news metadata. |
| **Topics & Regions** | `/topics` | Subject-first exploration across *all* formats (*"everything on housing"*) | 2-level controlled taxonomy (e.g., `Housing → Affordability, Zoning, Evictions`) + a Great Lakes basin/city index (`Superior`, `Michigan`, `Huron`, `Erie`, `Ontario`, `Duluth`, `Milwaukee`, `Detroit`, etc.) showing live cross-format counts per topic. |

**Archive Home (`/`) secondary entry band — Browse by Year (2014–2026):**
Rather than burning a 7th top-level nav slot, embed a clickable **12-year timeline histogram** on the Archive Home and inside `/browse` (linking to `/timeline` and `/browse?year=2023`). Listeners immediately see how WKRV's output grew across podcasts, sessions, and investigations over 12 years and can jump into any era in one click.

**Global Search (Type-Ahead with Intent Chips):**
Header search queries titles, descriptions, guests, artists, **and full transcripts** where available. Instead of returning only flat links, type-ahead proposes structured filter shortcuts:
- Typing `"20 minute shipping"` → offers `Apply: Duration 15–30 min · Topic: Maritime & Shipping` alongside matching transcript hits.
- Typing `"housing"` → groups `Topic: Housing`, `Investigation: Locked Out (4 parts)`, and `Top interview hits`.

---

## 2. Multi-Attribute Facets & Boolean Logic

### Core Boolean Contract
- **AND-across facets:** Selecting values in different facet groups narrows the result set (intersection).
- **OR-within facets (default):** Selecting multiple values inside a categorical facet broadens that dimension (union), because listeners selecting *Folk* and *Bluegrass* or *2022* and *2023* want either.
- **Strictly conjunctive (AND-within) tags:** Used *only* where co-occurrence is the unmistakable intent—specifically **`Includes / Features` flags** (audio, editorial, and accessibility requirements) and an **explicit opt-in `Match all` mode** for co-occurring `People` or `Topics`. Never silently flip a facet's rule without surfacing the operator in the UI.
- **Disjunctive facet counts:** Counts beside unselected options inside an OR-facet are calculated *with that facet's own selections relaxed*, so selecting `Folk` still shows accurate counts for `Blues (42)` or `Americana (61)` instead of collapsing them to `0`.

### Facet Specification

| Facet Group | Sample Values | UI Control | Visibility | Within-Facet Logic | Rationale |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Collection** *(container)* | `Daily News`, `Podcast`, `Investigative Series`, `Live Music Session` | Checkboxes / top segmented pills | Always visible | **OR-within** | Lets listeners compare or combine formats (e.g., `Podcast OR Investigative Series`). |
| **Show / Series** | The 9 podcasts, flagship news shows, named investigative series | Searchable multi-select list grouped by *Active*, *Concluded*, *Investigations* | Always visible (narrows counts dynamically) | **OR-within** | Supports comparing two shows or pulling episodes from a set of series. |
| **Duration** | `< 5 min`, `5–15 min`, `15–30 min`, `30–60 min`, `60+ min` *(+ custom min–max inputs)* | Checkboxes + optional collapsible slider/inputs | Always visible | **OR-within** (buckets); inclusive range for custom min–max | Buckets handle fast mobile tapping (`15–30 min` captures *"20-minute stories"*); custom inputs cover edge requests (`18–25 min`). |
| **Air Date / Year** | `2014` … `2026` *(+ custom From/To date picker)* | Interactive year histogram bars + date inputs | Always visible | **OR-within** (discrete years); inclusive range for dates | Handles both *"from 2023"* and non-contiguous comparisons (*"2016 or 2024"*). |
| **Topic** *(2-level hierarchy)* | `Housing` (`Affordability`, `Zoning`, `Evictions`), `Economy` (`Maritime & Shipping`, `Labor`), `Environment`, `Policy & Courts`, `Arts & Culture` | Expandable tree checkboxes (collapsed to parent level by default) | Always visible; demoted to *More filters* when `Collection = Music Session` | **OR-within** (default); selecting a parent expands to all children. Optional **`Match all`** pill appears once 2+ topics are checked. | Keeps subject browsing broad by default while letting researchers intersect two topics (e.g., `Housing AND Environment`) explicitly. |
| **Region / Basin** | `Great Lakes Basin` → `Lake Superior`, `Michigan`, `Huron`, `Erie`, `Ontario`; `Seaway`; metro areas (`Duluth`, `Chicago`, `Detroit`, etc.) | Hierarchical checkboxes + quick basin chips | Always visible | **OR-within** (parent includes children) | Disambiguates geography from subject matter so *"Great Lakes shipping"* hits clean coordinates. |
| **Story / Session Form** | *Spoken:* `Reported Feature`, `Interview`, `Panel / Town Hall`, `Commentary`, `Documentary`<br>*Music:* `Solo Set`, `Full Band`, `In-Studio Acoustic`, `Festival Remote` | Checkboxes (grouped dynamically to match active `Collection`) | Contextual to active collection (both shown when unfiltered) | **OR-within** | Distinguishes editorial *form* (`Interview`) from *container* (`Podcast` vs. `Daily News`). |
| **Music Genre** | `Folk`, `Americana`, `Blues`, `Indie`, `Jazz`, `Classical`, `Hip-Hop`, `Anishinaabe / Regional Traditional` | Searchable checkboxes / chips | Shown prominently when `Music Session` is selected (or inside *More filters* otherwise) | **OR-within** | Prevents music genres from cluttering news/policy workflows while remaining reachable cross-format. |
| **People (Guests, Hosts, Artists)** | Speakers, reporters, interviewees, bands/musicians *(role-tagged internally)* | Type-ahead token picker with role badge (`Guest`, `Host`, `Artist`) | Collapsed by default under *People & Credit* | **OR-within** (default) with explicit toggle: **`Any selected`** vs. **`Appearing together (ALL)`** | Lets fans grab *"all sessions by X or Y"* by default, or switch to conjunctive mode to find joint panels/collaborations. |
| **`Includes` *(Strictly Conjunctive Tags)*** | `Has Interview`, `Has Transcript`, `Has Chapter Markers`, `Has Studio Video`, `Includes Archival Tape`, `Has Follow-Up Update`, `Downloadable MP3`, `Series Part` | Toggle pills labeled **"Must include all selected"** | Always visible (compact section) | **AND-within (strictly conjunctive)** | Checking `Has Interview` + `Has Transcript` unambiguously means *both* must be present. Separating **`Has Interview`** here solves the classic radio edge case where a *Reported Feature* **also** contains an interview. |
| **Collection Status** | `Ongoing`, `Concluded / Archive`, `Retired` | Radio / checkboxes | Inside `Shows & Podcasts` / `More filters` | **OR-within** | Helps listeners tell active feeds from completed 12-year archive runs. |

### Zero-Result & Ambiguity Guardrails
- **Sort options:** Default to **Relevance** when text search is active, **Newest First** for general browse, **Part Order (1 → N)** automatically inside an investigative series, plus **Oldest First** and **Duration (Shortest / Longest)**.
- **Empty-count values:** Show `0`-count sibling values *disabled/muted* (rather than disappearing mid-session) so layouts don't jump unexpectedly; hide completely irrelevant conditional facets behind *More filters* when another collection is isolated.
- **No-results recovery:** Never render a blank screen. Automatically suggest the single smallest relaxation that restores results (e.g., *"0 results match all filters. Remove `Year: 2023` (14 results across 2015–2026) or switch `Match all topics` to `Match any` (9 results)."*).
- **Example Boolean expressions shown in the active filter tray:**
  - *Query 1:* `(Topic: Maritime & Shipping) AND (Region: Great Lakes Basin) AND (Duration: 15–30 min)`
  - *Query 2:* `(Topic: Housing) AND (Form: Interview OR Includes: Has Interview)` *(or via clean chip: `Topic: Housing` **AND** `Includes: Has Interview`, matching daily news clips, podcasts, and investigative parts alike)*
  - *Query 3:* `(Collection: Live Music Session) AND (Genre: Folk) AND (Year: 2023)`

---

## 3. Polyhierarchy & Canonical URL Architecture (No Duplicate URLs)

A single recording frequently wears multiple hats—for example, *Part 2 of the investigative series "Locked Out"* may have originally aired as *Episode 114 of the podcast "Harbor Line"*, carry the topic *Housing*, include an *Interview*, and be tagged *Lake Michigan* and *2024*.

### Principle: One Recording = One Asset Record = One Canonical URL

```text
Collection / Hub Pages (Curated views — NOT duplicate audio pages)
├── /shows/harbor-line                   ──┐
├── /investigations/locked-out           ──┼──► ALL link to ONE canonical item URL:
├── /topics/housing                      ──┤    /listen/a4829-the-voucher-gap
├── /people/maya-chen                    ──┤
└── /browse?topic=housing&has=interview  ──┘

Legacy nested URL (if migrating)
└── /shows/harbor-line/ep-114            ──► HTTP 301 ──► /listen/a4829-the-voucher-gap
```

### Data Model & Ownership Rules
Each distinct audio master gets an **immutable short opaque ID** (`a4829`) + a human-readable slug (`the-voucher-gap`):

- **Why ID-first flat URLs (`/listen/<id>-<slug>`) over show-scoped URLs (`/shows/<show>/<slug>`):**
  - Moving an episode, rebranding a podcast, retiring a show, or cross-listing an episode into an investigative series **never changes its URL** or spawns a second competing page.
  - Headline/slug edits trigger an automatic `301` redirect to the current slug while matching on `a4829`.
- **Single `primary_membership` vs. many-to-many `secondary_memberships[]`:**
  - `primary_membership`: the originating production container (e.g., `Harbor Line · Ep. 114`)—sets the **default canonical breadcrumb**, default show badge, and owning RSS feed metadata.
  - `secondary_memberships[]`: typed relational links carrying sequence metadata when applicable (e.g., `{ collection: "locked-out", type: "investigation", part: 2, total_parts: 4 }`), plus tags (`topics[]`, `regions[]`, `people[]`, `includes[]`).
  - **One shared database row** holds the audio file, duration, waveform, transcript, play counts, chapter markers, and listener resume timestamp—so metrics and resume state never split.
- **Deduplication in browse and search results:**
  - Result queries return `DISTINCT asset_id`. An episode matching *both* `Podcast` and `Investigative Series` (or two OR'd topics) renders **once**, displaying both badges inline (e.g., `Harbor Line · Ep. 114` · `Part 2 of 4 · Locked Out`).
- **Context preservation without duplicate URLs:**
  - **Default (cleanest):** Pass arrival context (`from_series`, `from_browse_state`, `scroll_offset`) via `history.state` / `sessionStorage` so shared and crawled URLs stay completely clean (`/listen/a4829-the-voucher-gap`).
  - **Fallback for deep links / open-in-new-tab series queues:** Support an optional non-canonical `?ctx=series:locked-out` parameter that sets the in-page sequence rail, **while always outputting** `<link rel="canonical" href="https://wkrv.org/listen/a4829-the-voucher-gap">`, omitting `?ctx=` from sitemaps, and keying analytics/play-progress solely on `a4829`.
- **Search engine & feed hygiene:**
  - Curated hubs (`/shows/*`, `/investigations/*`, `/topics/*`, `/music/genres/*`, `/years/*`) and `/listen/*` pages are **indexed** with JSON-LD `AudioObject` / `PodcastEpisode` referencing the canonical `@id` and listing secondary `isPartOf` collections.
  - Combinatorial `/browse?...` URLs remain shareable and bookmarkable for listeners, with `noindex, follow` (or canonicalized to `/browse`) so crawlers do not churn through unbounded filter combinations.
- **Important edge case — when to create a second URL:**
  - Cross-posting the **exact same audio recording** = **1 canonical URL**.
  - Publishing a **distinct cut or edition** (e.g., a 4-minute Daily News excerpt pulled from a 48-minute podcast, or a 90-minute omnibus special compiling 3 episodes) = **distinct audio files, distinct durations, distinct transcripts → distinct canonical URLs**, linked bidirectionally via typed relationships (`excerpt_of` / `full_version_of` / `compiled_from` / `follow_up_to`).

---

## 4. Wayfinding Cues for Deep Archive Exploration

Listeners get lost in deep audio archives in two places: **(1) several filters deep inside browse results**, and **(2) landing directly on an old or cross-listed episode** (via search, social share, or jumping sideways through tags). Six coordinated cues keep orientation clear:

### A. Inside Browse & Filter Results
1. **Explicit Active-Filter Bar with Visible Operators:**
   Pin a compact summary tray above results that renders every active constraint as removable chips **with literal connectors**, e.g.:
   `[Topic: Housing ×]` `AND` `[Includes: Has Interview ×]` `AND` `[Format: Podcast × OR Daily News ×]` — `48 recordings (2014–2026) · Clear all`.
2. **12-Year Coverage Sparkline:**
   Display a thin bar histogram (`2014–2026`) reflecting *currently matched items* so listeners immediately see whether housing interviews cluster in 2022–2025 or span all 12 years—and can click a single bar to zoom into that year.
3. **Result Range + Restored Scroll/State:**
   Use numbered or *"Load more"* pagination with clear anchors (`Showing 1–24 of 142`). Sync filters, sort, and page offset to the URL so pressing **Back** from a deep episode returns the listener to the exact filtered slice and scroll position—never back to the top of the homepage.

### B. On Deep Archive Item Pages
4. **Dual-Layer Orientation (Canonical Home + Arrival Return Path):**
   Display the episode's **canonical home breadcrumb** unconditionally so external visitors always understand what show made the piece—and add a slim **contextual return bar** whenever the listener arrived from a secondary hub or filtered browse.
5. **Dual Sequence Rails ("This Series" vs. "This Show"):**
   For cross-listed episodes, distinguish *editorial story order* (`Part 1 → 2 → 3 → 4` of the investigation) from *broadcast chronology* (`Ep. 113 ← → Ep. 115` of the podcast) in clearly titled modules so listeners never confuse them.
6. **Temporal, Status & "Why It Matched" Signals:**
   - Stamp **original air date + age indicator** (`Originally aired Oct 14, 2016 · 10 yrs ago`) beside archival badges (`Concluded series`, `Follow-up published Mar 2024`, `Transcript available`) so old reporting is never misread as breaking news.
   - Inside long episodes, show **chapter markers + searchable transcript**; when arriving from a keyword search, highlight the matching transcript timestamp (`"…housing vouchers stalled…" · 18:42 — Jump to moment`).
   - Group metadata tags under **"Explore related in archive"** (`Housing`, `Lake Michigan`, `Has Interview`, `Maya Chen`) so every lateral jump feels deliberate.
7. **Persistent Mini-Player Identity:**
   Dock a bottom audio player that retains the playing item's title, show/series badge, scrub bar, and a one-click **`Go to episode`** link—allowing listeners to keep digging through topics, years, or search results without losing track of what is playing.

### Item Page Wireframe (Cross-Listed Episode)

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│ ← Back to "Locked Out" investigation (or Back to Housing · Interviews [48])  │
│ Archive / Shows & Podcasts / Harbor Line / Ep. 114                           │
├──────────────────────────────────────────────────────────────────────────────┤
│ [INVESTIGATION · PART 2 OF 4]  [PODCAST: HARBOR LINE]  [TRANSCRIPT]          │
│                                                                              │
│ The Voucher Gap: Why Subsidized Leases Sit Empty                             │
│ Originally aired Apr 18, 2024 (2 yrs ago) · 26 min · Follow-up: Jan 2025 ↗  │
│                                                                              │
│ [ ▶ Play Episode (26:14) ]   [ + Queue ]   [ Share canonical link ]          │
│ ▓▓▓▓▓▓▓▓▓░░░░░░░░░░░  00:00  |  06:10 Background  |  18:42 Landlord intv.    │
├────────────────────────────────────────────┬─────────────────────────────────┤
│ Summary & Searchable Transcript            │ SERIES ORDER: Locked Out        │
│ [Search inside episode…]                   │  ✓ 1. Empty Lots, Full Lists    │
│  18:42  "Housing vouchers don't fail on    │  ● 2. The Voucher Gap (Current) │
│          paper—they fail on timing…"       │  ○ 3. Inside Housing Court      │
│                                            │  ○ 4. Four Cities, Four Fixes   │
│ Explore related in archive                 │                                 │
│  Topics:  [Housing] [Public Policy]        │ BROADCAST ORDER: Harbor Line    │
│  Region:  [Lake Michigan] [Milwaukee]      │  ← Ep. 113  |  Ep. 115 →        │
│  Form:    [Reported Feature]               │                                 │
│  Includes:[Has Interview] [Has Transcript] │ Related editions                │
│  Voices:  [Maya Chen] [D. Alvarez]         │  ▸ 4-min Daily News cut (2024)  │
└────────────────────────────────────────────┴─────────────────────────────────┘
│ Docked Player: Harbor Line · "The Voucher Gap" (18:42 / 26:14) [Go to item]  │
└──────────────────────────────────────────────────────────────────────────────┘
```

---

## 5. Tracing the Three Listener Journeys

| Listener Need | Entry Point | Active Filter Expression | Key Wayfinding Cue on Arrival |
| :--- | :--- | :--- | :--- |
| **"20-minute Great Lakes shipping stories"** | `Explore Archive` or Search type-ahead | `(Topic: Maritime & Shipping) AND (Region: Great Lakes Basin) AND (Duration: 15–30 min)` | Chips show exact duration bracket (`15–30 min`) + option to tweak custom range (`18–25 min`); air-date badge flags older vs. recent reporting. |
| **"All episodes with interviews about housing"** | `Topics → Housing` (or `Explore Archive`) | `(Topic: Housing) AND (Includes: Has Interview)` *(returns Daily News, Podcasts, and Investigation parts—each once)* | Result cards badge collection (`Daily News`, `Harbor Line`, `Part 2 of 4 · Locked Out`); clicking a podcast/series part opens its single canonical `/listen/` URL with a `← Back to Housing · Interviews` bar. |
| **"Live folk sessions from 2023"** | `Music Sessions` | `(Collection: Live Music Session) AND (Genre: Folk) AND (Year: 2023)` | Music-specific facets (`Genre`, `Session Form`, `Artist`) stay front-and-center while news topics recede; `2023` lights up on the 12-year session sparkline; sibling genre counts (`Americana`, `Blues`) remain accurate via disjunctive counting. |
