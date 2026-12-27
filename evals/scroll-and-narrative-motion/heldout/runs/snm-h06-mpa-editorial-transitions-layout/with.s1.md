Here is the transition and navigation architecture for the 4-part Northshore Journal series—built purely on server-rendered HTML and progressive CSS with zero SPA router or scroll-hijacking runtime.

---

### 1. Cross-Document View Transitions Rules

Opt both the index page and all four chapter templates into native MPA view transitions so same-origin navigations morph smoothly in supporting browsers and fall back to standard instant page loads everywhere else.

```css
/* Shared across index.html and part-1.html .. part-4.html */
@view-transition {
  navigation: auto;
}

/* Keep the root document swap brisk so prose doesn't linger mid-fade */
::view-transition-old(root),
::view-transition-new(root) {
  animation-duration: 240ms;
  animation-timing-function: ease-out;
}
```

**Operational rules:**
- **SSR hero readiness:** Render the chapter hero image (with explicit `width`/`height` or `aspect-ratio`, `fetchpriority="high"`, and no `loading="lazy"`) and headline in the initial HTML payload. If needed, add `<link rel="expect" href="#chapter-hero" blocking="render">` in `<head>` so the browser snapshots the incoming hero after it is parsed rather than flashing an empty frame.
- **Persistent chrome layering:** If the series masthead/section header is shared across pages, give it its own name (`view-transition-name: series-header; view-transition-class: editorial-chrome;`) and elevate its pseudo-element (`::view-transition-group(series-header) { z-index: 10; }`) so morphing cover art slides cleanly *beneath* the header rather than colliding with it.
- **Brief durations:** Keep shared-element morphs in the **260–320ms** range (`ease-out`) so transitions feel editorial without slowing down readers skimming between parts.

---

### 2. Shared-Element Naming and Grouping

Two visible elements on the same page may never share a `view-transition-name` at snapshot time, or the browser aborts the entire transition. Because the series has a fixed set of 4 chapters, assign **deterministic, chapter-scoped names** in HTML/CSS and group shared animation rules with `view-transition-class`.

| Element | Index Cover Card (Part *N*, 1–4) | Chapter *N* Hero | `view-transition-class` |
|---|---|---|---|
| Lead photograph | `chapter-N-media` | `chapter-N-media` | `editorial-media` |
| Chapter title | `chapter-N-title` | `chapter-N-title` | `editorial-heading` |
| Part label / kicker | `chapter-N-kicker` | `chapter-N-kicker` | `editorial-heading` |
| Sticky section header | *(omitted or `series-header`)* | `series-header` | `editorial-chrome` |

**Why static per-chapter names win here:** With 4 fixed chapters, every card on the index already has a unique name on screen (`chapter-1-media` through `chapter-4-media`), and Chapter 2 only renders `chapter-2-media`. Both forward clicks and browser **Back/Forward** navigations match automatically with zero JavaScript.

```html
<!-- Index cover card (Part 2) -->
<article class="cover-card">
  <figure class="cover-card__media" style="view-transition-name: chapter-2-media;">
    <img src="/img/part-2-hero.webp" width="1600" height="1000" alt="...">
  </figure>
  <p class="cover-card__kicker" style="view-transition-name: chapter-2-kicker;">Part II</p>
  <h2 class="cover-card__title" style="view-transition-name: chapter-2-title;">
    <a href="/series/part-2/">The Dredging Ledger</a>
  </h2>
</article>

<!-- Chapter 2 hero (/series/part-2/) -->
<header id="chapter-hero" class="chapter-hero">
  <figure class="chapter-hero__media" style="view-transition-name: chapter-2-media;">
    <img src="/img/part-2-hero.webp" width="1600" height="1000" alt="..." fetchpriority="high">
  </figure>
  <p class="chapter-hero__kicker" style="view-transition-name: chapter-2-kicker;">Part II</p>
  <h1 class="chapter-hero__title" style="view-transition-name: chapter-2-title;">
    The Dredging Ledger
  </h1>
</header>
```

```css
/* Group shared rules with view-transition-class instead of repeating 4x */
.cover-card__media,
.chapter-hero__media {
  view-transition-class: editorial-media;
}

.cover-card__title,
.chapter-hero__title,
.cover-card__kicker,
.chapter-hero__kicker {
  view-transition-class: editorial-heading;
}

::view-transition-group(.editorial-media) {
  animation-duration: 300ms;
  animation-timing-function: cubic-bezier(0.22, 1, 0.36, 1);
  overflow: clip;
}

/* Prevent aspect-ratio stretching when a 4:3 card morphs into a 16:9 hero */
::view-transition-old(.editorial-media),
::view-transition-new(.editorial-media) {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

::view-transition-group(.editorial-heading) {
  animation-duration: 280ms;
  animation-timing-function: ease-out;
}
```

---

### 3. Anchor-Jump Offset & Sticky Layout Hygiene

Drive all sticky clearances from a single header-height token so TOC jumps, footnote links, footnote return links, and the midway sticky map stay in sync across breakpoints.

```css
:root {
  --header-height: 3.75rem; /* Update in media queries if header height changes */
  --anchor-gap: 1.25rem;
  --scroll-offset: calc(var(--header-height) + var(--anchor-gap));
}

/* Document-wide baseline for fragment jumps and browser focus/find scrolling */
html {
  scroll-padding-top: var(--scroll-offset);
}

/* Explicit per-target offsets for TOC headings, footnotes, back-refs, and map beats */
:is(h2, h3, h4)[id],
.map-beat[id],
.footnotes li[id],
sup[id^="fnref-"] {
  scroll-margin-top: var(--scroll-offset);
}
```

**Sticky header + interactive sticky map guardrails:**
- **Never break `position: sticky` with `overflow: hidden`:** Use `overflow-x: clip` on `body` and page wrappers instead of `overflow: hidden` or `overflow-x: hidden`, which create a scroll container and silently disable sticky positioning.
- **Stable viewport height for the map stage:** Size the sticky map container with `100svh` (plus `100vh` fallback) and `align-items: start` on its CSS Grid row so mobile browser bar retraction does not jump the map mid-beat:
  ```css
  .chapter-shell {
    overflow-x: clip;
  }

  .map-section {
    display: grid;
    grid-template-columns: minmax(0, 1.15fr) minmax(0, 0.85fr);
    align-items: start;
    gap: 2rem;
  }

  .map-stage {
    position: sticky;
    top: calc(var(--header-height) + 0.75rem);
    height: calc(100vh - var(--header-height) - 1.5rem);
    height: calc(100svh - var(--header-height) - 1.5rem);
  }
  ```
- **Mobile map clearance:** On narrow viewports (`@media (max-width: 48rem)`), either unpin the map into stacked beats with static keyframes, or—if keeping a compact pinned map band (`32–38svh`)—increase `scroll-margin-top` on `.map-beat[id]` to `calc(var(--header-height) + 38svh + 1rem)` so jumping to a map beat never tucks its caption behind the map.
- **Footnote round-trips:** Give both the footnote entry (`<li id="fn-4">`) and the inline citation (`<sup id="fnref-4"><a href="#fn-4">4</a></sup>`) matching IDs and `scroll-margin-top` so jumping down to a source and clicking "↩ Back" both land cleanly in view.

---

### 4. Back-Button, History, and Find-in-Page Integrity

- **Native scroll honesty:** Do not intercept `wheel`, `touchmove`, or anchor clicks with virtual smooth-scroll libraries (`preventDefault()`). Keep standard `<a href>` navigation for chapter links, TOC links (`#section-2`), and footnotes (`#fn-4` / `#fnref-4`).
- **History & Back-button continuity:**
  - Standard hash links push clean entries onto browser history: reading prose → clicking `#fn-4` → pressing **Back** returns to `#fnref-4` at the exact offset; pressing **Back** from Chapter 2 returns to the index cover page, triggers the reverse `chapter-2-*` view transition automatically, and lets the browser restore the reader's prior scroll position on the cover page.
  - Keep pages **BFCache-eligible** (no `unload` handlers, no `Cache-Control: no-store` on public editorial HTML) so Back/Forward stays instantaneous.
- **Find-in-page (`Cmd+F` / `Ctrl+F`) parity:**
  - Keep every chapter paragraph, map beat caption, and footnote in normal document flow at full layout height with base `opacity: 1` (never hidden at `opacity: 0` waiting for an `IntersectionObserver`, and never collapsed behind `display: none` tabs inside the map sequence).
  - Keep `scroll-behavior: auto` as the default on `html`. Native `scroll-padding-top` ensures `Ctrl+F` matches scroll into view below the sticky header without fighting smooth-scroll lag.

---

### 5. Reduced-Motion Behavior (WCAG 2.3.3)

Under WCAG 2.3.3, navigation-triggered morphs and scroll-driven map transitions are **not** exempt from `prefers-reduced-motion: reduce`.

```css
@media (prefers-reduced-motion: reduce) {
  /* 1. Disable spatial card-to-hero morphs; fall back to a brief root cross-fade */
  .cover-card__media,
  .chapter-hero__media,
  .cover-card__title,
  .chapter-hero__title,
  .cover-card__kicker,
  .chapter-hero__kicker {
    view-transition-name: none !important;
  }

  ::view-transition-old(root),
  ::view-transition-new(root) {
    animation-duration: 120ms;
  }

  /* 2. Instant anchor jumps (TOC, footnotes, map beats) */
  html {
    scroll-behavior: auto;
  }

  /* 3. Collapse sticky map scroll runway into static/stepped beats */
  .map-section {
    display: block;
  }

  .map-stage {
    position: static;
    height: auto;
    aspect-ratio: 16 / 10;
  }

  .map-beat {
    min-block-size: auto;
  }
}
```

**Interactive map behavior under `reduce`:**
- Disable scroll-scrubbed camera pans/zooms and parallax layers.
- Pair each map beat with a clean stepped state (discrete layer/marker swap when selected via beat buttons or scrolled into view, or static per-beat map stills stacked inline) so every reader gets the full investigative narrative and interactive map data with zero vestibular motion.

---

*Assumptions: All 5 pages share the same origin and serve evergreen browsers with progressive enhancement (non-supporting browsers receive standard MPA loads with intact anchor offsets and sticky layouts).*
