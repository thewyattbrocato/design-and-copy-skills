Here is a transition and navigation architecture for Northshore Journal’s 4-part server-rendered MPA series. It keeps standard HTML navigation as the source of truth, layers cross-document View Transitions as progressive enhancement, and prevents the sticky header and sticky map beat from breaking anchor jumps, back-button state, or Find-in-Page.

---

### 1. Cross-Document View Transitions Rules

#### Opt-in & Render-Blocking Readiness
Both the cover page and every chapter page must opt in via CSS. Because MPA transitions capture the *new* document's snapshot on first paint, use render-blocking hints and image preloads so the chapter hero is laid out before the snapshot is taken.

```css
/* Shared series stylesheet (loaded on cover + all 4 chapters) */
@media (prefers-reduced-motion: no-preference) {
  @view-transition {
    navigation: auto;
  }
}
```

```html
<!-- In <head> of each chapter page (e.g., /series/part-1/) -->
<link rel="expect" href="#chapter-hero" blocking="render">
<link rel="preload" as="image" href="/media/part-1-hero.webp" fetchpriority="high">
```

- Always declare explicit `width` and `height` (or `aspect-ratio`) on cover card images and chapter hero images so the browser never captures a `0×0` or shifted snapshot.
- Unsupported browsers (or cross-origin / hard-reload navigations) simply fall back to standard instant MPA navigation.

#### Route-Aware Transition Types
Not every navigation should morph a hero. Classify navigations into three explicit types using `pageswap` (outgoing) and `pagereveal` (incoming), then style each type with `:active-view-transition-type(...)`:

| Navigation | Type | Visual Behavior |
| :--- | :--- | :--- |
| Cover → Chapter | `cover-to-chapter` | Card artwork & part label morph into chapter hero; rest of cover crossfades out (`320ms`, editorial ease-out). |
| Chapter → Cover (incl. Back) | `chapter-to-cover` | Chapter hero reverses into its specific cover card (if visible in viewport); otherwise falls back to root crossfade. |
| Chapter → Chapter (e.g., "Next Part") | `chapter-to-chapter` | No hero morph. Persistent sticky header stays anchored; article body does a subtle crossfade (`220ms`). |
| In-chapter `#hash` jump | *(none)* | Cross-document view transitions do not fire on same-document fragment navigations. |

---

### 2. Shared-Element Naming and Grouping

#### Dynamic Assignment vs. Static Slugs
Every `view-transition-name` on a document must be unique at snapshot time; duplicates abort the transition.

- **Recommended pattern (Dynamic via `pageswap` / `pagereveal`)**: Assign generic names (`chapter-media`, `chapter-kicker`) **only** to the active cover card involved in the navigation, and statically on the single chapter hero. This avoids creating 8–12 unnecessary GPU snapshot layers for the 3 unselected cards, prevents unselected cards from detaching from the root fade, and cleanly handles Back-button returns.
- **Zero-JS fallback option**: Because there are only 4 chapters, static per-chapter names (`part-1-media` … `part-4-media`) also work without JS if you prefer zero script dependency, at the cost of extra snapshot groups and no offscreen-card guard.

#### Naming & Class Architecture
Use `view-transition-class` to share animation rules across named elements without duplicating selectors:

```css
/* Chapter hero (static on chapter pages) */
.chapter-hero__media {
  view-transition-name: chapter-media;
  view-transition-class: editorial-media;
}
.chapter-hero__kicker {
  view-transition-name: chapter-kicker;
  view-transition-class: editorial-kicker;
}

/* Sticky header: only morph/persist on chapter-to-chapter navigations */
:active-view-transition-type(chapter-to-chapter) .chapter-sticky-header {
  view-transition-name: chapter-header;
  view-transition-class: editorial-chrome;
}

/* Never snapshot the mid-page interactive sticky map beat */
.sticky-map-beat,
.sticky-map-beat * {
  view-transition-name: none;
}
```

#### Morphing Mechanics (Print-to-Digital Polish)
1. **Aspect-ratio safe image morphing** (cover cards are typically 4:3 or 3:2; chapter heroes are 16:9 or full-bleed):
   ```css
   ::view-transition-group(.editorial-media) {
     animation-duration: 360ms;
     animation-timing-function: cubic-bezier(0.22, 1, 0.36, 1);
   }
   ::view-transition-image-pair(.editorial-media) {
     overflow: clip;
   }
   ::view-transition-old(.editorial-media),
   ::view-transition-new(.editorial-media) {
     height: 100%;
     width: 100%;
     object-fit: cover;
   }
   ```
2. **Avoid stretching display headlines**: Cover card titles and chapter H1s wrap at different line lengths and font sizes. Either:
   - **Preferred**: Morph only the hero artwork (`chapter-media`) and short single-line part kicker (`chapter-kicker`), and let the chapter headline enter with a clean vertical fade-in (`10px` translate + opacity) inside the root or its own non-morphed group.
   - If you must morph the title, set `width: fit-content` and `object-fit: none; object-position: left top;` on the old/new snapshots so letterforms crossfade instead of warping.
3. **Layering**: Keep `::view-transition-group(.editorial-chrome)` at a higher `z-index` than `::view-transition-group(.editorial-media)` and `::view-transition-group(root)` so the sticky header never slips behind the morphing hero on chapter-to-chapter hops.

#### `pageswap` / `pagereveal` Controller (Shared Script)
```js
const reduceMotion = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const getChapterSlug = (url) => new URL(url).pathname.match(/\/(part-[1-4])\/?$/)?.[1] ?? null;

function isInViewport(el) {
  const r = el.getBoundingClientRect();
  return r.bottom > 0 && r.top < innerHeight;
}

function setCardTransitionNames(slug, active) {
  const card = document.querySelector(`[data-chapter="${slug}"]`);
  if (!card) return;
  if (active && !isInViewport(card)) return; // Guard against offscreen fly-in
  card.querySelector('.card__media')?.style.setProperty('view-transition-name', active ? 'chapter-media' : '');
  card.querySelector('.card__kicker')?.style.setProperty('view-transition-name', active ? 'chapter-kicker' : '');
}

window.addEventListener('pageswap', (e) => {
  if (!e.viewTransition || reduceMotion()) return;
  const fromSlug = getChapterSlug(e.activation.from.url);
  const toSlug = getChapterSlug(e.activation.entry.url);

  if (!fromSlug && toSlug) {
    e.viewTransition.types.add('cover-to-chapter');
    setCardTransitionNames(toSlug, true);
    e.viewTransition.finished.finally(() => setCardTransitionNames(toSlug, false));
  } else if (fromSlug && !toSlug) {
    e.viewTransition.types.add('chapter-to-cover');
  } else if (fromSlug && toSlug && fromSlug !== toSlug) {
    e.viewTransition.types.add('chapter-to-chapter');
  }
});

window.addEventListener('pagereveal', (e) => {
  if (!e.viewTransition || !navigation?.activation || reduceMotion()) return;
  const fromSlug = getChapterSlug(navigation.activation.from.url);
  const toSlug = getChapterSlug(navigation.activation.entry.url);

  if (!fromSlug && toSlug) {
    e.viewTransition.types.add('cover-to-chapter');
  } else if (fromSlug && !toSlug) {
    e.viewTransition.types.add('chapter-to-cover');
    setCardTransitionNames(fromSlug, true);
    e.viewTransition.finished.finally(() => setCardTransitionNames(fromSlug, false));
  } else if (fromSlug && toSlug && fromSlug !== toSlug) {
    e.viewTransition.types.add('chapter-to-chapter');
  }
});
```

---

### 3. Anchor-Jump Offset Handling

#### Global Scrollport Offset + Dynamic Header Measurement
Use `scroll-padding-top` on `html` as the primary mechanism. Unlike per-heading hacks, `scroll-padding-top` automatically handles TOC fragment links, footnote jumps, Find-in-Page scrolling, and keyboard focus scrolling.

```css
:root {
  --sticky-header-h: 64px;       /* Safe SSR fallback before JS measures */
  --anchor-buffer: 24px;         /* Editorial breathing room below header */
  --sticky-map-mobile-h: 38svh;  /* Mobile pinned map height */
}

html {
  scroll-padding-top: calc(var(--sticky-header-h) + var(--anchor-buffer));
}

@media (prefers-reduced-motion: no-preference) {
  html {
    scroll-behavior: smooth;
  }
}

/* Extra context when jumping back to an inline footnote reference in body copy */
a[id^="fnref-"] {
  scroll-margin-top: calc(var(--sticky-header-h) + 4rem);
}

/* Mobile sticky map beat: headings inside the beat need clearance under BOTH header + pinned map */
@media (max-width: 900px) {
  .sticky-map-beat [id] {
    scroll-margin-top: calc(var(--sticky-header-h) + var(--sticky-map-mobile-h) + 16px);
  }
}
```

Sync `--sticky-header-h` when the header wraps across viewports or user font-size changes:

```js
const header = document.querySelector('.chapter-sticky-header');
if (header) {
  new ResizeObserver(([entry]) => {
    const h = Math.ceil(entry.borderBoxSize?.[0]?.blockSize ?? header.offsetHeight);
    document.documentElement.style.setProperty('--sticky-header-h', `${h}px`);
  }).observe(header);
}
```

#### Sticky Map Beat Layout Constraint
- Never place `overflow: hidden` on any ancestor of `.chapter-sticky-header` or `.sticky-map-beat` (it disables `position: sticky`). Use `overflow-x: clip` on `body` / page wrappers instead.
- Position the sticky map at `top: var(--sticky-header-h)` so it docks cleanly beneath the sticky header rather than colliding with it.

#### Footnote & Target Orientation
Near the bottom of a chapter (where the footnotes list lives), the browser cannot scroll the last footnote all the way to the top of the viewport. Pair native anchors with a `:target` indicator so the reader's eye lands immediately on the right item:

```html
<!-- Inline reference -->
<sup id="fnref-3"><a href="#fn-3" aria-describedby="footnotes-heading">3</a></sup>

<!-- Footnote entry -->
<li id="fn-3">
  Court filings from March 2024...
  <a href="#fnref-3" class="fn-backlink" aria-label="Back to reference 3">↩</a>
</li>
```

```css
:is(section[id], h2[id], h3[id], li[id^="fn-"], sup[id^="fnref-"]):target {
  background-color: color-mix(in srgb, var(--accent-warm) 14%, transparent);
  outline: 2px solid color-mix(in srgb, var(--accent-warm) 45%, transparent);
  outline-offset: 4px;
  border-radius: 2px;
}
```

---

### 4. Back-Button and Find-in-Page Integrity

#### Back-Button & bfcache Integrity
- **Pure MPA links**: Use standard `<a href="...">` for cover cards, chapter-to-chapter links, TOC jumps, and footnotes. Never hijack navigation with `preventDefault()` + `history.pushState()`.
- **bfcache eligibility**:
  - Do not attach `unload` listeners anywhere.
  - Serve chapter and cover HTML without `Cache-Control: no-store` (use `no-cache` or short `max-age` with revalidation if needed).
  - Always clear transient `view-transition-name` inline styles in `viewTransition.finished.finally(...)` **and** defensively on `pageshow` when `event.persisted` is `true`, so a bfcache-restored cover page never carries stale names into the next transition.
- **Scroll restoration**: Leave `history.scrollRestoration = 'auto'`. When returning from Part 2 to the cover via Back, the browser restores the cover's prior scroll offset *before* `pagereveal` snapshots the new state, allowing Part 2's hero to morph back into Card 2's exact position.
- **Footnote back-links**: Keep `<a href="#fnref-3">` as a real anchor rather than `history.back()`. If a reader arrives directly at `/part-2/#fn-3` from a shared link, `history.back()` would eject them from the site; `#fnref-3` always scrolls to the paragraph, while the browser's own Back button still reverses `#fnref-3` → `#fn-3` naturally.

#### Find-in-Page (`Ctrl+F` / `Cmd+F`) Integrity
- **Real DOM text everywhere**: Keep all chapter prose, footnotes, TOC labels, and map beat narrative captions/annotations as real HTML text in normal document flow—never exclusively inside `<canvas>`, WebGL layers, or unsearchable images.
- **Collapsible drawers (e.g., mobile TOC or map data table)**:
  - Use native `<details>` or `hidden="until-found"` (never `display: none`) for any collapsed text that readers might search for.
  - Listen for `beforematch` to open the container and sync `aria-expanded="true"` when Find-in-Page matches inside it.
- **Sticky chrome & map beat safety**:
  - `scroll-padding-top` on `html` keeps Find-in-Page matches visible below the sticky header.
  - Disable scroll-wheel zoom on the interactive map by default (require explicit click/"Explore map" toggle or modifier key) so scrolling or jumping to a Find-in-Page match near the map beat never gets hijacked by map zoom.
  - Drive map beat camera/layer updates via `IntersectionObserver` on the narrative step cards so a Find-in-Page jump directly into beat 4 automatically updates the sticky map to match beat 4.

---

### 5. Reduced-Motion Behavior

Respect `@media (prefers-reduced-motion: reduce)` across all three motion surfaces (page transitions, anchor scrolling, and the sticky map beat) without sacrificing clarity or navigation offsets:

| Surface | Default (`no-preference`) | Reduced Motion (`reduce`) |
| :--- | :--- | :--- |
| **Cross-document transitions** | `@view-transition { navigation: auto; }` with hero/kicker shared-element morph (`360ms`). | **Either** disable `@view-transition` entirely (as shown in Section 1) for zero motion, **or** strip all `view-transition-name`s (except `root`) and keep a pure opacity-only root crossfade (`120ms`, zero translation/scale). |
| **Anchor jumps (TOC & footnotes)** | `scroll-behavior: smooth` with full `scroll-padding-top` / `scroll-margin-top`. | `scroll-behavior: auto` (instant jump) with the **exact same** `scroll-padding-top` / `scroll-margin-top` offsets. |
| **`:target` highlight** | Soft fade-in background tint. | Static tint/outline (`transition: none; animation: none`). |
| **Interactive sticky map beat** | Smooth camera `flyTo()` / animated pan-zoom between narrative beats. | Map remains sticky/readable, but beat transitions call instant `jumpTo()` / opacity swap with zero camera sweep. |

```css
@media (prefers-reduced-motion: reduce) {
  html {
    scroll-behavior: auto;
  }
  .chapter-hero__media,
  .chapter-hero__kicker,
  .chapter-sticky-header {
    view-transition-name: none !important;
  }
  *, *::before, *::after {
    scroll-behavior: auto;
  }
}
```

---

### Verification Checklist Before Launch
1. **Duplicate-name check**: Confirm no two visible elements share a `view-transition-name` during `pageswap` or `pagereveal`, including after rapid Back → Forward → Back clicks.
2. **bfcache check**: Verify in Chrome DevTools (*Application → Back/forward cache*) that cover and chapter pages restore from bfcache with zero blockers.
3. **Header wrap check**: Test at 320px, 768px, and 200% browser zoom to verify `ResizeObserver` updates `--sticky-header-h` and TOC/footnote jumps never clip headings.
4. **Mobile map beat jump**: Jump directly to a heading inside and immediately after the sticky map beat at mobile width to confirm clearance under header + pinned map.
5. **Find-in-Page check**: Search for a word inside a footnote, inside a collapsed mobile TOC/map transcript, and inside the 3rd map beat; verify the match scrolls into view unobstructed and updates the map state.
