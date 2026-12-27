This design sizes the WKRV archive as a large, multi-attribute audio collection: a shallow hierarchy picks the broad kind of audio, a shared faceted browser handles cross-cutting narrowing across all 12 years, and every episode keeps one permanent canonical home regardless of how many topics or collections reference it.

> **Assumptions:** This architecture assumes WKRV wants all 12 years of news, 9 podcasts, studio music sessions, and investigative series discoverable inside one unified archive, while non-archive station operations (governance, underwriting, press, policies) sit outside the primary browse bar. Choices below reflect information-architecture judgment rather than validated listener logs.

---

## 1. Navigation Layers and Top-Level Browse Entry Points

Keep sibling links in each layer on **one organizing axis** so listeners never see formats, topics, and internal departments mixed in the same row.

### Navigation Layers

| Layer | Items & Placement | Job |
| --- | --- | --- |
| **Primary navigation** (top bar, identical everywhere) | `All Audio` (`/archive`), `News` (`/news`), `Podcasts` (`/podcasts`), `Music Sessions` (`/music-sessions`), `Investigations` (`/investigations`) | **Program/collection axis only.** `All Audio` opens the full cross-format archive; the four peers open dedicated hubs for each audio type. |
| **Utility zone** (far right of header) | Prominent `Search` input (scoped to `All Audio` by default), plus station utilities such as `Listen Live`, `Schedule`, and `Saved` (if listener accounts exist) | High-frequency session actions, kept out of the collection row. |
| **Secondary / local nav** (inside each section hub) | Section-specific browse controls (e.g., alphabetical/series index inside `Podcasts`, year jump links inside `News` and `Music Sessions`, series cards inside `Investigations`) | Shows siblings inside the active branch; visually separates local navigation from cross-links to other sections. |
| **Footer** (grouped columns, every page) | `About WKRV`, `Support / Donate`, `Underwriting`, `Board & Governance`, `FCC Public File`, `Press`, `Accessibility`, `Contact`, `Transcript & Correction Policy` | Keeps institutional, legal, operational, and sponsor links reachable without crowding listener discovery. |

### Secondary Browse Entry Points (on `/archive`)

Because listeners also think by subject, time, or length—not just format—place separate, single-axis entry strips on the `All Audio` landing page **below the search bar and primary collection strip**. Every card links directly into `/archive` with query parameters applied (no cloned category trees):

- **By Topic:** curated high-level subject cards (such as `Housing`, `Great Lakes Shipping`, `Environment & Water`, `Labor & Economy`, `Local Government`, `Arts & Culture`, `Health`) linking to `/archive?topic=great-lakes-shipping`, etc.
- **By Year:** chronological strip covering the 12-year span (`2026` back to `2015`) linking to `/archive?year=2023`, etc.
- **By Duration:** preset listening-length cards (`Under 5 min`, `5–15 min`, `15–30 min`, `30–60 min`, `Over 60 min`) linking to `/archive?duration=15-30`, etc.
- **By Show & Series:** compact index of the 9 original podcasts and every investigative series, linking to each show or series hub.

---

## 2. Multi-Attribute Facets and Boolean Logic

Every structured filter lives inside `/archive` (and carries over pre-scoped when a listener visits `/news`, `/music-sessions`, or `/podcasts` sub-browse views). All active query, filter, sort, and page states are stored in URL query parameters so filtered views are shareable, reloadable, and Back-button-safe.

### Facet Model

All **independent facets combine with `AND` (intersection)** across groups. Within-facet logic follows the underlying data model:

| Facet (in task-priority order) | Visibility | Data Model | Within-Facet Logic | Cross-Facet Logic | Values / Control |
| --- | --- | --- | --- | --- | --- |
| **Program Type** | Global | Multi-valued only for cross-show investigative episodes; single-valued otherwise | **`OR`** (union) | **`AND`** | `Daily news`, `Podcast`, `Live music session`, `Investigative series` (includes both standalone series and cross-show investigative podcast episodes) |
| **Topic** | Global | Multi-valued subject tags | **`OR`** (union) | **`AND`** | Controlled editorial list (show 5–8 first with `Show more`); `OR` lets listeners gather related beats rather than hitting empty intersections |
| **Duration** | Global | Single numeric field (air length) | **`OR`** across preset buckets, **or** one inclusive custom range (`Min–Max min`) | **`AND`** | `Under 5 min`, `5–15 min`, `15–30 min`, `30–60 min`, `Over 60 min`, plus optional custom minute bounds |
| **Year / Air Date** | Global | Single immutable air date | **`OR`** across checked years, **or** one inclusive `From–To` date range | **`AND`** | `2026` through `2015`, plus optional custom date range |
| **Show / Series** | Global | Multi-valued membership (home show + optional cross-show series) | **`OR`** (union) | **`AND`** | The 9 podcasts + each multi-part investigative series (`Show more` past first 5–8) |
| **Music Genre** | Contextual (visible on `/music-sessions` or when `Live music session` is selected) | Single primary genre (or curated style tags) | **`OR`** (union) | **`AND`** | e.g., `Folk`, `Jazz`, `Indie`, `Blues`, `Classical` (hidden on news/podcast-only views to avoid clutter) |
| **Region / Lake** | Secondary (collapsed by default; promote only if tagged consistently across legacy audio) | Multi-valued geography | **`OR`** (union) | **`AND`** | `Lake Superior`, `Lake Michigan`, `Lake Huron`, `Lake Erie`, `Lake Ontario`, `St. Lawrence`, `Basin-wide` |
| **Audio Elements** *(strictly conjunctive)* | Global | Multi-valued co-occurring production traits | **`AND`** (**must include every checked tag**) | **`AND`** | `Interview`, `Field reporting`, `Archival audio`, `Live performance`, `Panel discussion`, `Listener call-in` |
| **Accessibility** *(strictly conjunctive, separate group)* | Global | Multi-valued access attributes | **`AND`** (**must include every checked tag**) | **`AND`** | `Transcript available` (plus any other access attribute WKRV maintains per record) |

**Why two strictly conjunctive (`AND`-within) groups exist—and stay separated:**
1. **`Audio Elements` (`AND` within):** An episode can contain *both* an interview and archival audio (or both an interview and live performance). Listeners checking multiple traits want every checked trait present in the same episode, not a loose union.
2. **`Accessibility` (`AND` within, isolated from content traits):** Access needs such as `Transcript available` are non-negotiable requirements, not preference toggles. Keeping them in their own group guarantees autocomplete, search, and zero-results recovery **never silently drop or relax them**.

**Sparse legacy metadata guard:** Expose a facet only for attributes WKRV consistently populates. For older archive years lacking `Audio Elements` or `Region / Lake` tags, label untagged records honestly as *not yet tagged* in metadata rather than implying they contain no interviews.

### How the Three Example Listener Queries Resolve

| Listener need | Filter combination | Example URL state | Logic check |
| --- | --- | --- | --- |
| *"20-minute Great Lakes shipping stories"* | `Topic: Great Lakes Shipping` + `Duration: 15–30 min` (or custom `18–22 min`) | `/archive?topic=great-lakes-shipping&duration=15-30` | Leaves `Program Type` open so news segments, podcasts, and investigations all qualify. |
| *"all episodes with interviews about housing"* | `Topic: Housing` + `Audio Elements: Interview` | `/archive?topic=housing&elements=interview` | `Topic` **`AND`** `Audio Elements`; adding `Field reporting` narrows to episodes containing **both** an interview and field reporting. |
| *"live folk sessions from 2023"* | `Program Type: Live music session` + `Music Genre: Folk` + `Year: 2023` | `/archive?type=music-session&genre=folk&year=2023` | Selecting `Live music session` reveals `Music Genre`; all three independent facets intersect with `AND`. |

### Dynamic Counts, Active-Filter Strip, Sort, and Zero-Results Recovery

- **Dynamic counts (never static archive totals):** Compute counts against the current query and active filters. Inside `OR`-within facets (`Topic`, `Year`, `Program Type`, etc.), exclude that facet's own selection when calculating sibling counts so listeners see how many additional episodes checking another option would add. Inside cross-facet constraints and `AND`-within groups (`Audio Elements`, `Accessibility`), show counts against the full active set and keep zero-count options visible in muted disabled state with `(0)` and a non-color cue (such as a disabled checkbox) rather than sending listeners into empty clicks.
- **Persistent active-filter bar** (always visible above results, never trapped inside a closed drawer):
  - Shows total live matches and a brief plain-language logic line when multiple facets combine (e.g., matching *all* selected groups and *all* checked `Audio Elements`).
  - Displays removable chips naming **both facet and value** (`Topic: Housing ×`, `Audio Elements: Interview ×`, `Accessibility: Transcript available ×`).
  - Shows `Clear all` once two or more browse filters are active, while keeping any active `Accessibility` filter explicitly labeled so clearing content filters never wipes it silently.
  - Keeps **Sort** visually separate from filters, defaulting to neutral factual orders: `Newest first` for browsing `/archive`, `/news`, `/podcasts`, and `/music-sessions`; `Part order (1 → N)` inside an investigative series hub; `Relevance` when a keyword query is active. Do not default to "Most popular" without real listener-usage data.
- **Search and grouped autocomplete:** Default search scope is `All Audio`; inside a subsection (e.g., one show), display a visible removable scope chip (`In: Harbor Line ×`) with one-click `Search all audio`. Index titles, show/series names, hosts, guests, artists, topics, transcripts, and common synonyms/typos, returning compact groups (`Shows & Series`, `Topics`, `People & Artists`, `Episodes`). Never silently bypass active `Accessibility` filters in autocomplete; if a title matches but lacks a required transcript, state why it is excluded and require an explicit click to lift the constraint.
- **Zero-results recovery:** Echo the exact query and active filters, pinpoint which single removable constraint unlocks matches (verified against live counts), and offer one-click individual relaxation—without ever auto-dropping `Accessibility` filters or blending relaxed suggestions into exact matches (place relaxed results under a separate heading naming the lifted filter). Always keep top-level collection links visible as exits, and never show contradictory states (such as a zero-match banner beside a "Show matches" action).

---

## 3. Handling Dual Membership Without Duplicate URLs

Broadcast episodes have a **permanent originating container** (the program that aired them), whereas topics and cross-show investigative collections are **cross-cutting lenses**. Assign every audio item exactly one canonical home and URL matching its originating container:

| Audio item type | Canonical URL pattern | Matching canonical breadcrumb |
| --- | --- | --- |
| Podcast episode | `/podcasts/harbor-line/winter-locks` | `Home / Podcasts / Harbor Line / Winter Locks` |
| Daily news segment | `/news/2023/zoning-board-housing-vote` | `Home / News / 2023 / Zoning Board Housing Vote` |
| Live studio music session | `/music-sessions/2023/cedar-trio` | `Home / Music Sessions / 2023 / Cedar Trio` |
| Standalone investigative series part | `/investigations/port-labor-2022/part-2-dock-safety` | `Home / Investigations / Port Labor 2022 / Part 2: Dock Safety` |

All URLs are lowercase, ASCII, hyphen-separated, free of file extensions or internal department prefixes, and normalized to one trailing-slash policy.

### Case: Podcast Episode + Investigative Topic / Cross-Show Series

Suppose *Winter Locks* is an episode of the podcast *Harbor Line*, carries the investigative topic `Great Lakes Shipping`, and is also featured as Part 3 of the multi-part investigative series *Great Lakes Freight*:

1. **One canonical URL only:** It lives solely at `/podcasts/harbor-line/winter-locks`. Topics never generate episode folders (clicking `Great Lakes Shipping` goes to `/archive?topic=great-lakes-shipping`), and the investigative series hub never clones the episode at `/investigations/great-lakes-freight/winter-locks`.
2. **Deterministic tie-breaker for co-published episodes:** If an episode belongs to one of the 9 ongoing podcast feeds, that podcast owns the canonical URL. Only an investigative series produced outside the 9 podcast feeds owns a canonical path under `/investigations/<series>/<episode>`.
3. **Cross-links instead of copies:** The series collection page (`/investigations/great-lakes-freight`) lists *Winter Locks* directly using its canonical `/podcasts/harbor-line/winter-locks` link and adds a clear origin label (`From Harbor Line`) so listeners expect the shift to *Harbor Line*'s breadcrumb on arrival.
4. **Search and filter indexing stays unified:** In the archive facet index, *Winter Locks* carries `Program Type: Podcast` **and** `Investigative series`, plus `Show / Series: Harbor Line` **and** `Great Lakes Freight`, plus `Topic: Great Lakes Shipping`. Filtering from any angle finds the single canonical page and never duplicates it in result lists or splits search credit/analytics across URLs.

---

## 4. Wayfinding Cues for Deep Archive Exploration

Every episode page must orient a listener immediately—even when opened from a shared link, bookmark, or external search—by answering *what site this is*, *where they are inside it*, and *where they can go next*:

- **Persistent active navigation and heading parity:** Highlight the item's canonical top-level section in the primary bar (`Podcasts` stays highlighted on `/podcasts/harbor-line/winter-locks`) and match the episode heading verbatim to the link label used in lists.
- **Canonical location breadcrumbs (1:1 with URL segments):** Show the item's single canonical path (`Home / Podcasts / Harbor Line / Winter Locks`), with every ancestor linking to a real parent page and the current episode title as plain text. Never insert search terms, active filters, audience hubs, or browsing history into this trail. Omit breadcrumbs on the archive homepage and flat single-level directory indexes where primary navigation already establishes location.
- **Separate, session-only return link:** When a listener arrives from `/archive` search or filtered results, show a distinct return link near the breadcrumb (e.g., `← Back to results: Topic: Housing, Audio Elements: Interview`). Because it relies on session context, it disappears cleanly on direct entry from bookmarks or shared links without breaking the page's navigation.
- **Compact episode context strip:** Immediately beneath the title, surface the **program name**, **original air date** (essential in a 12-year archive so listeners immediately spot a 2016 report versus a 2026 one), **duration**, **host/reporter/artist**, and **transcript status**.
- **Two clearly separated onward-navigation blocks:**
  - **Sequential listening** (local/series order): For multi-part investigative items (including cross-show podcast episodes), display a permanent `Featured in Great Lakes Freight · Part 3 of 5` strip with `Previous part`, `Next part`, and a link to the full series hub—separate from the canonical breadcrumb. For regular podcast episodes, news segments, or music sessions, show `Previous / Next` within the same show or year.
  - **Cross-cutting discovery** ("Explore related"): Display clickable `Topic`, `Audio Elements`, `Music Genre` (when relevant), and `Region / Lake` tags that deep-link straight back into `/archive` filtered to that attribute, followed by a compact `Related episodes` list pointing to canonical URLs.
- **In-page and cross-page listening cues:** Add jump links/chapter markers and timestamped transcript links on longer episodes so listeners can land directly on a specific interview or segment, paired with a persistent mini-player footer showing the currently playing title, show, air year, and a one-click link back to its canonical episode page while browsing elsewhere in the archive.

---

### Quick Validation Note (Design Judgment vs. Listener Evidence)

Before locking final labels, check existing station logs (top internal searches, zero-result queries, and listener requests for old clips) if available, and run one lightweight **tree test** using neutral tasks that do not echo your nav labels (for example: *"Find a multi-part reporting project about Great Lakes shipping"* or *"Find a 2023 studio performance by a folk group"*). Specifically verify whether listeners check `Investigations` versus `Podcasts` first for dual-member series, and confirm legacy tagging completeness for `Audio Elements` so promoted facets deliver reliable results. Set a clear pass/directness rule up front for keeping a placement versus revising it.
