Here is a production-ready transition and navigation architecture for **Northshore Journal’s** 4-part server-rendered MPA investigative series. It relies on standard HTML/CSS primitives (Cross-Document View Transitions Level 2, CSS Scroll Padding/Margin, native browser history) with a small, progressive-enhancement JS layer (`pageswap` / `pagereveal`) to handle edge cases cleanly.

---

### 1. Cross-Document View Transitions Rules

#### Opt-in and render blocking
Include `@view-transition` in the shared stylesheet loaded by the index cover page and all 4 chapter pages (same-origin):

```css
/* Shared series stylesheet */
@media (prefers-reduced-motion: no-preference) {
  @view-transition {
    navigation: auto;
  }
}
```

Because cross-document transitions snapshot the **first rendered frame** of the incoming page, prevent hero layout shifts or empty image boxes by blocking initial render *only* on the above-the-fold hero (never on the full article or the midway interactive map):

```html
<!-- Chapter page <head> -->
<link rel="preload" as="image" href="/media/ch-1-hero.avif" fetchpriority="high">
<link rel="expect" blocking="render" href="#chapter-hero">
```

```html
<!-- Cover page <head> -->
<link rel="expect" blocking="render" href="#series-cards">
```

#### Navigation types (`cover-to-chapter`, `chapter-to-cover`, `chapter-to-chapter`)
Use `pageswap` (outgoing) and `pagereveal` (incoming) to classify navigations via `viewTransition.types`, and skip transitions on reloads:

```js
// Shared transition-types.js (loaded in <head> with defer or inline)
function classifyTransition(fromUrl, toUrl) {
  const from = new URL(fromUrl).pathname;
  const to = new URL(toUrl).pathname;
  const isCover = (p) => p === '/series/' || p === '/series/index.html';

  if (isCover(from) && !isCover(to)) return 'cover-to-chapter';
  if (!isCover(from) && isCover(to)) return 'chapter-to-cover';
  if (!isCover(from) && !isCover(to) && from !== to) return 'chapter-to-chapter';
  return 'none';
}

window.addEventListener('pageswap', (e) => {
  if (!e.viewTransition) return;
  if (e.activation.navigationType === 'reload') {
    e.viewTransition.skipTransition();
    return;
  }
  const type = classifyTransition(e.activation.from.url, e.activation.entry.url);
  if (type !== 'none') e.viewTransition.types.add(type);
});

window.addEventListener('pagereveal', (e) => {
  if (!e.viewTransition || !navigation.activation) return;
  if (navigation.activation.navigationType === 'reload') {
    e.viewTransition.skipTransition();
    return;
  }
  const type = classifyTransition(
    navigation.activation.from.url,
    navigation.activation.entry.url
  );
  if (type !== 'none') e.viewTransition.types.add(type);
});
```

#### Isolating the sticky header and sticky map beat
* **Sticky section header**: Give the chapter’s sticky header its own `view-transition-name: chapter-header` (only on chapter pages) so it fades/slides in independently at a higher `z-index` rather than morphing with the body snapshot.
* **Sticky interactive map beat**: **Never** assign a `view-transition-name` to the map or any ancestor of a `position: sticky` element (`view-transition-name` establishes a containing block and stacking context, which can break sticky behavior or capture oversized GPU layers). Use `overflow-x: clip` (never `overflow: hidden`) on page wrappers so `position: sticky` continues to work.

---

### 2. Shared-Element Naming, Grouping, and Magazine Continuity

#### Naming strategy: deterministic slugs + just-in-time scoping
Every `view-transition-name` active during a snapshot must be unique on the page; duplicates abort the entire transition.

For a 4-part series, use deterministic per-chapter slugs (`ch-1` through `ch-4`, or semantic slugs like `watershed`, `permits`, `runoff`, `reckoning`) paired with `view-transition-class` for shared styling:

* **Zero-JS baseline**: Each cover card and its matching chapter hero share slug-scoped names (`hero-media-ch-1`, `hero-title-ch-1`, `hero-kicker-ch-1`).
* **Recommended refinement (just-in-time scoping via `pageswap` / `pagereveal`)**: On the cover page, only attach `view-transition-name` to the *single* card matching the destination/source chapter. This keeps the other 3 cards inside the `root` snapshot so they gently dissolve away while the chosen card lifts seamlessly into the chapter hero, and lets you guard against off-screen cards on Back navigation (see §4).

```css
/* Shared grouping via view-transition-class (Level 2) */
@media (prefers-reduced-motion: no-preference) {
  [data-vt-role="media"]  { view-transition-class: vt-hero-media; }
  [data-vt-role="title"]  { view-transition-class: vt-hero-title; }
  [data-vt-role="kicker"] { view-transition-class: vt-hero-kicker; }

  /* Chapter page always names its own hero elements */
  .chapter-hero [data-vt-role="media"]  { view-transition-name: var(--vt-media); }
  .chapter-hero [data-vt-role="title"]  { view-transition-name: var(--vt-title); }
  .chapter-hero [data-vt-role="kicker"] { view-transition-name: var(--vt-kicker); }

  /* Cover page activates names only on the matched card */
  .cover-card[data-vt-active] [data-vt-role="media"]  { view-transition-name: var(--vt-media); }
  .cover-card[data-vt-active] [data-vt-role="title"]  { view-transition-name: var(--vt-title); }
  .cover-card[data-vt-active] [data-vt-role="kicker"] { view-transition-name: var(--vt-kicker); }
}
```

#### Print-to-digital continuity (aspect ratios, type, and layering)
1. **Prevent photo distortion across aspect ratios** (e.g., 4:3 cover card → 16:9 chapter hero):
   ```css
   ::view-transition-image-pair(.vt-hero-media) {
     overflow: clip;
   }
   ::view-transition-old(.vt-hero-media),
   ::view-transition-new(.vt-hero-media) {
     width: 100%;
     height: 100%;
     object-fit: cover;
     object-position: center;
   }
   ```
2. **Prevent headline squishing**: Headlines change font size and line breaks between card and hero. Let the bounding box translate while the old/new text snapshots crossfade without distorting aspect ratio:
   ```css
   ::view-transition-old(.vt-hero-title),
   ::view-transition-new(.vt-hero-title) {
     height: 100%;
     width: auto;
     max-width: none;
     object-fit: contain;
     object-position: left top;
   }
   ```
3. **Editorial timing & layering**:
   ```css
   ::view-transition-group(.vt-hero-media)  { z-index: 2; }
   ::view-transition-group(.vt-hero-kicker),
   ::view-transition-group(.vt-hero-title)  { z-index: 3; }
   ::view-transition-group(chapter-header)  { z-index: 4; }

   :active-view-transition-type(cover-to-chapter, chapter-to-cover) {
     &::view-transition-group(.vt-hero-media),
     &::view-transition-group(.vt-hero-title),
     &::view-transition-group(.vt-hero-kicker) {
       animation-duration: 420ms;
       animation-timing-function: cubic-bezier(0.22, 1, 0.36, 1);
     }
     &::view-transition-old(root),
     &::view-transition-new(root) {
       animation-duration: 280ms;
     }
   }

   /* Chapter-to-chapter: quiet crossfade, no hero morph */
   :active-view-transition-type(chapter-to-chapter) {
     &::view-transition-old(root),
     &::view-transition-new(root) {
       animation-duration: 220ms;
     }
   }
   ```
   *(If the card headline overlays the photo inside a rounded container, keep `z-index` ordering as above; you can progressively enhance with `view-transition-group: contain` where supported so rounded clipping persists mid-flight.)*

---

### 3. Anchor-Jump Offset Handling (TOC & Footnotes)

#### Single source of truth for sticky offset
Use CSS custom properties with **both** `scroll-padding-top` (on `html`) and `scroll-margin-top` (on targets)—never negative-margin/padding hacks:

```css
:root {
  --sticky-header-h: 3.5rem;
  --anchor-gap: 1.5rem;
  --scroll-offset: calc(var(--sticky-header-h) + var(--anchor-gap));
}

html {
  /* Protects all fragment jumps, keyboard Tab focus, Text Fragments, and Find-in-Page */
  scroll-padding-top: var(--scroll-offset);
}

/* Explicit target offsets for fine-grained control */
main :is(h2, h3, section)[id] {
  scroll-margin-top: var(--scroll-offset);
}

/* Footnotes at bottom of chapter */
li[id^="fn-"] {
  scroll-margin-top: var(--scroll-offset);
}

/* Inline footnote back-link targets: add extra context above so the reader sees the preceding line */
sup[id^="fnref-"] {
  scroll-margin-top: calc(var(--sticky-header-h) + 4rem);
}
```

#### Dynamic sticky header height
If the sticky section header wraps to two lines on mobile or expands to show a chapter subhead, keep `--sticky-header-h` accurate with a lightweight `ResizeObserver`:

```js
const header = document.querySelector('.sticky-section-header');
if (header && 'ResizeObserver' in window) {
  new ResizeObserver(([entry]) => {
    document.documentElement.style.setProperty(
      '--sticky-header-h',
      `${Math.ceil(entry.borderBoxSize[0].blockSize)}px`
    );
  }).observe(header);
}
```

#### Sticky interactive map beat clearance
* Pin the sticky map *below* the sticky header (`top: var(--sticky-header-h)`) with a `z-index` strictly lower than the sticky header.
* Place TOC anchor IDs on the **outer map-beat `<section id="...">`** or on **non-sticky narrative step blocks** in the scrolling column—never inside the pinned map layer itself.
* On mobile, if the map pins at the top of the viewport above scrolling narrative steps, increase `scroll-margin-top` on narrative step targets inside the map beat by the pinned map height (`calc(var(--sticky-header-h) + var(--mobile-map-h) + 1rem)`).

#### Scroll behavior, focus, and `:target` landing cue
* Gate `html { scroll-behavior: smooth; }` inside `@media (prefers-reduced-motion: no-preference)`.
* For long-distance footnote jumps (e.g., 6,000px down to endnotes and back), consider instant jumps or a subtle `:target` highlight so the reader doesn’t get motion-sick watching the whole article blur past:
  ```css
  :is(li[id^="fn-"], sup[id^="fnref-"], h2[id]):target {
    background-color: color-mix(in srgb, var(--accent) 14%, transparent);
    outline: 2px solid color-mix(in srgb, var(--accent) 40%, transparent);
    outline-offset: 3px;
    border-radius: 2px;
  }
  ```
* Add `tabindex="-1"` to target headings and footnotes (hiding the focus ring for pointer users via `:focus:not(:focus-visible) { outline: none; }`) so keyboard and screen-reader users move directly to the landed section or footnote return link.

---

### 4. Back-Button and Find-in-Page Integrity

#### Back-button integrity
1. **Preserve native MPA history & bfcache**:
   * Use standard `<a href="...">` links; do not intercept navigation with `history.pushState`.
   * Leave `history.scrollRestoration = 'auto'` so the browser restores exact scroll position *before* capturing the incoming view-transition snapshot.
   * Keep pages bfcache-eligible: no `unload` listeners, no `Cache-Control: no-store` on HTML responses, and clean up any active map/network handles in `pagehide`.
2. **Off-screen card guard on Back / "All Chapters"**:
   * If a reader lands directly on Chapter 4 (from a shared URL) and clicks "Back to Cover", the cover loads at `scrollY = 0` where Card 4 may be below the fold. In `pagereveal` on the cover page, only set `data-vt-active` on the card if it is actually intersecting the viewport:
     ```js
     function isInViewport(el) {
       const r = el.getBoundingClientRect();
       return r.bottom > 0 && r.top < window.innerHeight;
     }
     ```
     If off-screen, omit `data-vt-active` so the transition degrades cleanly to a `root` crossfade instead of flying the hero off the bottom of the screen.
3. **Never pollute history with map scroll steps**:
   * If the sticky interactive map beat syncs its active step to the URL, use `history.replaceState()`, never `pushState()`, so pressing Back leaves the chapter instead of stepping backward through 10 scroll triggers.
4. **Explicit footnote return links**:
   * Use `<a href="#fnref-7" aria-label="Return to text">↩</a>` on every footnote—never `history.back()`, which ejects readers who arrived directly at `#fn-7` from an external link.
5. **Browser swipe-back coexistence**:
   * Modern browsers (Safari/iOS, Chrome predictive back) suppress cross-document view transitions when a UA gesture preview already ran. Do not add custom JS page-exit animations that would double-animate after a swipe-back.

#### Find-in-Page (`Cmd+F` / `Ctrl+F`) integrity
1. **Keep all text in real DOM**:
   * Server-rendered prose, headings, footnotes, and **map-beat narrative captions/labels** must be real HTML text—never baked into Canvas/WebGL map layers.
2. **Avoid hiding searchable content with `display: none`**:
   * Render footnotes visibly at the bottom of each chapter (hover/click popovers can progressively enhance them without hiding the source list).
   * For any collapsible methodology boxes or data notes, use native `<details>`/`<summary>` or `hidden="until-found"` so browsers search inside them and auto-expand on match.
3. **Prevent sticky occlusion of matches**:
   * `scroll-padding-top: var(--scroll-offset)` on `html` keeps matched lines clear of the sticky section header.
   * On desktop, place the sticky map beat in a **side-by-side split layout** (scrolling text column beside the pinned map) rather than a full-width sticky overlay. On mobile, cap the pinned map height (`<= 38svh`) or unstick it when not in the active beat so Find-in-Page matches are never hidden behind the map.
4. **Never intercept `Cmd+F` / `Ctrl+F`**.

---

### 5. Reduced-Motion Behavior

Follow a **motion-opt-in** pattern using `@media (prefers-reduced-motion: no-preference)` so users who prefer reduced motion never experience scaling, sliding, or camera flights:

| Surface | `no-preference` | `prefers-reduced-motion: reduce` |
| :--- | :--- | :--- |
| **Cover ↔ Chapter transition** | Shared-element hero morph (420ms) + root crossfade | Disable shared-element `view-transition-name`s (no spatial morph). Either skip `@view-transition` entirely (instant MPA navigation) or allow a minimal 120ms opacity-only `root` fade. |
| **TOC & footnote jumps** | `scroll-behavior: smooth` (or instant for long footnotes) | `scroll-behavior: auto` (instant jump). Keep static `:target` highlight border/tint (no pulsing keyframes). |
| **Sticky interactive map beat** | Smooth `flyTo` / `easeTo` camera transitions between beats | Instant `jumpTo` / discrete layer swaps on beat change; disable scroll-scrubbed parallax or transforms. |

```css
/* Progressive motion opt-in */
@media (prefers-reduced-motion: no-preference) {
  html {
    scroll-behavior: smooth;
  }
}

/* Explicit safety net if @view-transition stays enabled for opacity-only fades */
@media (prefers-reduced-motion: reduce) {
  ::view-transition-group(*),
  ::view-transition-old(*),
  ::view-transition-new(*) {
    animation-duration: 0.001ms !important;
  }
}
```

In the interactive map controller, query `window.matchMedia('(prefers-reduced-motion: reduce)')` (and listen for `change` events) to switch between `map.flyTo(...)` and `map.jumpTo(...)`.

---

### Pre-Launch Verification Checklist
* **Transition integrity**: Test Cover → Ch 1–4 → Back (both button and trackpad/iOS swipe), Ch 1 → Ch 2, and hard Reload (should not animate). Verify direct-entry to Ch 4 → "All Chapters" degrades cleanly when Card 4 is below the fold.
* **Anchor precision**: Test every TOC link, footnote link, and `↩` return link at desktop and wrapped-header mobile widths—confirm zero heading/line clipping behind the sticky header.
* **Sticky map beat**: Scroll through the map beat, click Back (must leave the chapter, not step backward through map beats), and `Cmd+F` a place name mentioned inside the map beat.
* **Reduced motion**: Toggle `prefers-reduced-motion: reduce` in OS/DevTools and verify zero hero morphing, instant anchor jumps, static `:target` highlight, and instant map `jumpTo` updates.
