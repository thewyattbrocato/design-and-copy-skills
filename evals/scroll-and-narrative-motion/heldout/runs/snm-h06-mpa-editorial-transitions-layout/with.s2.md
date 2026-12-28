Here is the transition and navigation architecture for Northshore Journal’s 4-part server-rendered MPA series. It requires no SPA router, keeps native browser scrolling and history intact, and progressively enhances on browsers that support cross-document View Transitions.

---

### 1. Cross-Document View Transitions Rules

Opt every same-origin HTML document in the series (the index cover and all 4 chapter pages) into native MPA transitions in your shared stylesheet:

```css
@view-transition {
  navigation: auto;
}

/* Default root cross-fade: crisp and brief so reading never stalls */
::view-transition-old(root),
::view-transition-new(root) {
  animation-duration: 180ms;
  animation-timing-function: ease-out;
}
```

**Operational rules:**
- **Opt-in parity:** Both the source document (index) and destination document (chapter) must include `@view-transition { navigation: auto; }` on the same origin; otherwise the browser performs a standard navigation.
- **Prevent half-painted hero snapshots:** Give hero `<img>` elements explicit `width`, `height`, `aspect-ratio`, and `fetchpriority="high"` (no `loading="lazy"` on the hero). Optionally add `<link rel="expect" blocking="render" href="#chapter-hero">` in the chapter `<head>` so the browser waits for the hero DOM before capturing the incoming snapshot.
- **Keep durations brief:** Target `240–320ms` for the shared hero morph and `~180ms` for the root fade. Longer transitions make investigative journalism feel sluggish on repeat navigation.
- **Progressive enhancement:** Browsers without cross-document View Transitions ignore `@view-transition` and perform standard server-rendered navigation with zero broken state.

---

### 2. Shared-Element Naming and Grouping

Because all 4 chapter cards are visible on the index page at once, **every card must have a globally unique `view-transition-name`**. If two visible elements on the same page share a name at transition time, the browser aborts the entire view transition.

#### Naming convention (restrained to 1–2 focal elements per chapter)
Morph only the **cover image** (and optionally the **chapter title**). Avoid naming metadata, decks, or bylines—too many flying elements turn an editorial transition into clutter.

- **Index cover page:**
  - Card 1 image: `view-transition-name: ch1-hero;`
  - Card 2 image: `view-transition-name: ch2-hero;`
  - Card 3 image: `view-transition-name: ch3-hero;`
  - Card 4 image: `view-transition-name: ch4-hero;`
- **Chapter `N` page:**
  - Chapter `N` hero image: `view-transition-name: chN-hero;` (matching its cover card).
  - Persistent sticky section header (shared across chapters 1–4): `view-transition-name: series-header;` so it stays anchored during chapter-to-chapter navigation instead of cross-fading with the page body.

#### Shared grouping with `view-transition-class`
Use `view-transition-class` to define motion timing and aspect-ratio behavior once instead of duplicating rules per chapter:

```css
/* Applied to all 4 cover card images AND all 4 chapter hero images */
.series-hero-media {
  view-transition-class: editorial-media;
}

/* Applied to the sticky chapter header on chapter pages */
.series-header {
  view-transition-name: series-header;
  view-transition-class: editorial-chrome;
}

::view-transition-group(.editorial-media) {
  animation-duration: 280ms;
  animation-timing-function: cubic-bezier(0.22, 1, 0.36, 1);
}

/* Prevent aspect-ratio stretching between card crop and full-bleed hero */
::view-transition-old(.editorial-media),
::view-transition-new(.editorial-media) {
  height: 100%;
  width: 100%;
  object-fit: cover;
  overflow: clip;
}

::view-transition-group(.editorial-chrome) {
  z-index: 10;
  animation-duration: 180ms;
}
```

- **Chapter-to-chapter behavior:** Navigating from Chapter 1 (`ch1-hero`) to Chapter 2 (`ch2-hero`) has no matching hero name across the two documents, so the hero cleanly fades with the root while `series-header` stays pinned in place.
- **No name collisions:** Never assign `ch1-hero` to both the hero image and a "Read Next" card at the bottom of the same page.

---

### 3. Anchor-Jump Offset & Sticky Layout Hygiene

Use a single CSS custom property for the sticky header height (adjusted at breakpoints if the header wraps or changes height) plus a breathing gap:

```css
:root {
  --header-h: 4rem;
  --anchor-gap: 1.25rem;
  --anchor-offset: calc(var(--header-h) + var(--anchor-gap));
}

/* Global baseline for hash jumps, Ctrl+F matches, and focus scrolling */
html {
  scroll-padding-top: var(--anchor-offset);
}

/* Explicit target clearance for headings, TOC targets, footnotes, and map beats */
:is(h2, h3, h4, section, [id^="fn-"], [id^="fnref-"], .map-beat)[id] {
  scroll-margin-top: var(--anchor-offset);
}

/* Visual confirmation when landing on a footnote or returning to an inline citation */
:is([id^="fn-"], [id^="fnref-"]):target {
  outline: 2px solid color-mix(in srgb, currentColor 35%, transparent);
  outline-offset: 3px;
  border-radius: 2px;
}
```

#### Sticky section header & interactive sticky map beat hygiene
- **Never use `overflow: hidden` on ancestors:** Any ancestor with `overflow: hidden`, `auto`, or `scroll` breaks `position: sticky` for both the section header and the midway map stage. Use `overflow-x: clip` on page wrappers instead.
- **Stable viewport sizing (`svh`):** Size the sticky map stage with `100svh` (plus a `100vh` fallback) rather than `100vh` or `100dvh`, so mobile address-bar retraction does not resize the map mid-scroll:
  ```css
  .map-band {
    display: grid;
    grid-template-columns: minmax(0, 1fr) minmax(0, 1.2fr);
    align-items: start; /* Required: stretched grid items cannot stick */
  }

  .map-stage {
    position: sticky;
    top: var(--anchor-offset);
    max-block-size: calc(100vh - var(--anchor-offset) - 1rem);
    max-block-size: calc(100svh - var(--anchor-offset) - 1rem);
  }
  ```
- **Mobile map beat clearance:** On narrow viewports, either unpin the map into stacked per-beat stills/cards or pin a compact top map strip (`32–40svh`). If you keep a top map strip pinned on mobile, increase `.map-beat { scroll-margin-top: calc(var(--anchor-offset) + 38svh); }` so jumping directly to a mid-map beat doesn't tuck the beat's prose under the pinned map.
- **Smooth scrolling:** Gate `scroll-behavior: smooth` strictly inside `@media (prefers-reduced-motion: no-preference)`.

---

### 4. Back-Button, History, and Find-in-Page (`Ctrl+F`) Integrity

- **Standard links & bfcache:** Use plain `<a href="/series/chapter-1">` links with no `history.pushState` hijacking. Browser Back/Forward, right-click "Open in new tab", deep links (`/series/chapter-2#fn-4`), and bfcache scroll restoration work natively.
- **Automatic reverse morph on Back:** Because each cover card on the index page retains its static `chN-hero` name, pressing Back from Chapter 2 automatically reverses the transition from Chapter 2's hero back into Card 2 on the index page—with zero JavaScript.
- **No scroll-jacking:** Never call `preventDefault()` on `wheel` or `touchmove` for custom smooth scrolling. Native trackpad inertia, scrollbar dragging, `Space`/`PageDown`, and `Home`/`End` must remain untouched.
- **Map wheel/focus discipline:** Ensure the interactive map midway down does not capture vertical page-scroll `wheel` events by default (require an explicit map focus/toggle or `Ctrl`/pinch to zoom) and does not trap Tab focus.
- **Find-in-page (`Ctrl+F` / `Cmd+F`) parity:**
  - Keep all article copy, footnotes, and **every narrative beat of the sticky map** rendered in the DOM at full layout height (`opacity: 1; display: block;`) in document order—never hidden behind `display: none` tabs, off-screen virtualization, or `opacity: 0` waiting on JS/scroll.
  - Because `html { scroll-padding-top: var(--anchor-offset); }` is set globally, browser `Ctrl+F` jumps automatically scroll matched text into view below the sticky header.

---

### 5. Reduced-Motion Behavior (WCAG 2.3.3)

Scroll-linked and navigation-triggered motion are **not** exempt from `prefers-reduced-motion: reduce` under WCAG 2.3.3. Under reduced motion, remove spatial travel and morphs while keeping every transition, anchor jump, and map beat legible and functional:

```css
@media (prefers-reduced-motion: no-preference) {
  html {
    scroll-behavior: smooth;
  }
}

@media (prefers-reduced-motion: reduce) {
  html {
    scroll-behavior: auto;
  }

  /* Replace spatial hero morphs with a calm, brief cross-fade */
  ::view-transition-group(*) {
    animation-duration: 120ms;
  }
  ::view-transition-group(.editorial-media) {
    animation: none;
  }
  ::view-transition-old(.editorial-media),
  ::view-transition-new(.editorial-media) {
    animation-duration: 120ms;
  }

  /* Collapse tall pinned map runways into clean stacked/stepped beats */
  .map-band {
    display: block;
  }
  .map-stage {
    position: static;
    max-block-size: none;
  }
  .map-beat {
    min-block-size: auto;
  }
}
```

- **Interactive map under reduced motion:** Disable animated camera fly-tos, zoom easing, and scroll-scrubbed transitions; snap directly to each beat's map state (with explicit step buttons or static per-beat map frames) so readers can inspect every geographic beat without vestibular triggers.
- **No-JS resilience:** Base HTML renders every chapter hero, TOC, footnote, and map beat visible without JavaScript; view transitions and anchor offsets work in pure CSS.

---

*Assumptions:* Evergreen browser support with progressive enhancement for `@view-transition`, and a fixed-height sticky header on chapter pages (adjustable via `--header-h` media queries if it changes height on mobile).
