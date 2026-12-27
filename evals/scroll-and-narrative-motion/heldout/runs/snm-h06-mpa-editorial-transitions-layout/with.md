### 1. Cross-Document View Transitions Rules

Enable native MPA view transitions across the index cover page and all four chapter templates—no SPA framework or client-side router required.

- **Opt-in on both ends:** Include `@view-transition { navigation: auto; }` in the shared stylesheet loaded by the index page and every chapter page (all must be same-origin).
- **Brief, editorial pacing:** Keep shared-element morphs between **240–320 ms** with `ease-out` so the transition feels like turning a magazine spread rather than waiting on an animation.
- **Render consistency:** Ensure the `<head>` stylesheet is render-blocking (standard `<link rel="stylesheet">`) and the hero image carries explicit `width`/`height` (or `aspect-ratio`) plus `fetchpriority="high"` so the browser captures an accurate new-state snapshot before animating.
- **Progressive enhancement:** Browsers without cross-document view transitions perform a normal server-rendered navigation with zero broken state.

```css
/* Shared across index.html and chapter-1..4.html */
@view-transition {
  navigation: auto;
}

::view-transition-old(root),
::view-transition-new(root) {
  animation-duration: 240ms;
  animation-timing-function: ease-out;
}
```

---

### 2. Shared-Element Naming and Grouping

Two visible elements on the same page can **never** share a `view-transition-name` at transition time, or the browser aborts the entire transition. Because all 4 cover cards are visible on the index page simultaneously, assign **unique per-chapter names** and share styling through **`view-transition-class`**.

- **Unique names per chapter:** Pair each index card with its matching chapter hero (`chapter-1-cover` ↔ Chapter 1 hero image; `chapter-1-title` ↔ Chapter 1 `<h1>`; repeat for `2`–`4`).
- **Shared group classes:** Apply `view-transition-class: editorial-media` to all cover/hero images and `view-transition-class: editorial-title` to all card/hero headlines so one rule block governs timing and easing for all four chapters.
- **Sticky header layering:** Name the persistent header (`view-transition-name: series-header`) and lift its transition group `z-index` so morphing cover photography never passes over navigation chrome.

```html
<!-- Index cover page (card 1 of 4) -->
<article class="cover-card">
  <a href="/series/part-1/">
    <img src="/img/part-1-hero.jpg" alt="..." class="cover-media"
         style="view-transition-name: chapter-1-cover;">
    <h2 class="cover-title" style="view-transition-name: chapter-1-title;">
      Part 1: The Dredging Permits
    </h2>
  </a>
</article>

<!-- /series/part-1/ (chapter hero) -->
<header class="chapter-hero">
  <img src="/img/part-1-hero.jpg" alt="..." class="hero-media" fetchpriority="high"
       style="view-transition-name: chapter-1-cover;">
  <h1 class="hero-title" style="view-transition-name: chapter-1-title;">
    Part 1: The Dredging Permits
  </h1>
</header>
```

```css
.cover-media,
.hero-media {
  view-transition-class: editorial-media;
}

.cover-title,
.hero-title {
  view-transition-class: editorial-title;
}

.series-header {
  view-transition-name: series-header;
}

::view-transition-group(.editorial-media),
::view-transition-group(.editorial-title) {
  animation-duration: 280ms;
  animation-timing-function: ease-out;
}

/* Keep persistent chrome above morphing hero elements */
::view-transition-group(series-header) {
  z-index: 10;
}
```

*Note:* Keep the morph to 2 elements per chapter (image + headline). Avoid naming sub-elements like bylines, kickers, or deck paragraphs; letting them cross-fade cleanly with `root` prevents visual clutter.

---

### 3. Anchor-Jump Offset & Sticky Map Clearance

Drive both in-chapter jump offsets and the sticky map stage from a single `--header-height` token so headings, footnotes, and pinned beats never collide with the sticky header.

- **Global + target offsets:** Set `scroll-padding-top` on `html` for document-wide fragment jumps and focus scrolling, and pair it with `scroll-margin-top` on headings, map beat anchors, footnote items, and footnote back-references (`#fnref-*`) so jumping *to* a footnote and returning *back* to prose both land cleanly with breathing room (`1rem`).
- **Sticky map beat hygiene:**
  - Use `overflow-x: clip` (never `overflow: hidden` or `overflow: auto`) on page wrappers so `position: sticky` keeps working.
  - Set `align-items: start` on the grid row holding the sticky map so it does not stretch to the full narrative track height.
  - Size the pinned map with `100svh` (plus a `100vh` fallback) minus the sticky header height so mobile browser toolbar collapse does not resize the stage mid-scroll.

```css
:root {
  --header-height: 3.5rem;
  --anchor-gap: 1rem;
}

html {
  scroll-padding-top: calc(var(--header-height) + var(--anchor-gap));
}

/* ToC targets, map beats, footnotes, and footnote return refs */
:is(h2, h3, .map-beat, .footnote, .fn-ref)[id] {
  scroll-margin-top: calc(var(--header-height) + var(--anchor-gap));
}

/* Sticky layout hygiene for chapter shell + map beat */
.chapter-shell {
  overflow-x: clip; /* preserves position: sticky */
}

.map-section {
  display: grid;
  grid-template-columns: minmax(0, 1fr) minmax(0, 1.15fr);
  align-items: start;
  gap: 2rem;
}

.map-stage {
  position: sticky;
  top: calc(var(--header-height) + var(--anchor-gap));
  max-block-size: calc(100vh - var(--header-height) - 2rem);
  max-block-size: calc(100svh - var(--header-height) - 2rem);
}
```

---

### 4. Back-Button and Find-in-Page Integrity

- **Native navigation & history:** Use standard `<a href>` links for cover cards, chapter pagination, ToC jumps, and footnotes (`<a id="fnref-4" href="#fn-4">4</a>` ↔ `<li id="fn-4">...<a href="#fnref-4">↩</a></li>`). Do not intercept clicks with `history.pushState`, and never call `preventDefault()` on `wheel` or `touchmove` for virtual smooth scrolling.
- **Automatic Back-button reversal:** Because each index card has its own deterministic `view-transition-name` (`chapter-1-cover`…`chapter-4-cover`), pressing the browser Back button from Chapter 3 automatically matches Chapter 3's hero back to Card 3 on the index page with zero JavaScript, while preserving native scroll restoration and bfcache.
- **Find-in-page (`Ctrl+F` / `Cmd+F`) & keyboard parity:**
  - Keep every chapter paragraph, map-beat caption, and footnote rendered in document order at `opacity: 1` in base HTML/CSS (never hidden at `opacity: 0` waiting on JS or tucked inside `display: none` tabs).
  - Because `html` sets `scroll-padding-top`, browser find-in-page matches and `Tab` focus jumps also clear the sticky header.
  - Prefer native instant scrolling (or scope `scroll-behavior: smooth` strictly to ToC links inside `prefers-reduced-motion: no-preference`, not globally on `html` if it interferes with rapid `Ctrl+F` jumping).
- **Sticky map beat orientation:** Give each map beat a real anchor (`<section id="map-beat-2" class="map-beat">`) and a compact beat list/rail so keyboard and screen-reader users can jump directly to any map state.

---

### 5. Reduced-Motion Behavior (WCAG 2.3.3)

Navigation-triggered and scroll-triggered motion are **not** exempt under WCAG 2.3.3 (Animation from Interactions). Honor `@media (prefers-reduced-motion: reduce)` by default without requiring an on-page toggle:

- **View transitions:** Strip spatial morphs/slides from shared elements and collapse the document transition to a brief **120 ms** opacity cross-fade (or instant swap).
- **Sticky map beat:** Disable scroll-scrubbed map movement and parallax; collapse tall pinned runways (`min-block-size: auto`) into static stacked beats or stepped states controlled by explicit beat/Previous-Next buttons so every map state remains inspectable with zero scroll travel.
- **Anchor jumps:** Force `scroll-behavior: auto` so ToC and footnote jumps land immediately.

```css
@media (prefers-reduced-motion: reduce) {
  html {
    scroll-behavior: auto;
  }

  /* Simplify MPA view transitions to a short cross-fade, no spatial morph */
  ::view-transition-group(*),
  ::view-transition-old(*),
  ::view-transition-new(*) {
    animation-duration: 120ms;
  }

  ::view-transition-group(.editorial-media),
  ::view-transition-group(.editorial-title) {
    animation: none;
  }

  /* Collapse tall pinned map runways into static/stepped reading order */
  .map-stage {
    position: static;
    max-block-size: none;
  }

  .map-beat {
    min-block-size: auto;
  }
}
```

*Assumptions:*
1. The index and all four chapter pages are served from the same origin (required for cross-document `@view-transition`).
2. On narrow mobile viewports, the sticky map beat unpins into a stacked sequence or compact top band (`32–40svh`) rather than holding a full-height desktop runway.
