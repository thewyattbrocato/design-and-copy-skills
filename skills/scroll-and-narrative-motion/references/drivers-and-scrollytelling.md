# Drivers and scrollytelling

Load this when choosing whether scroll-linked motion fits a page, picking the right input driver, or specifying a pinned scrollytelling sequence.

## Choosing the motion driver

Pick the simplest driver that matches how the reader actually uses the page:

| Content and user goal | Default driver | Why |
|---|---|---|
| Docs, API reference, tables, pricing comparison, forms, checkout | **No scroll motion** | Readers scan, jump via anchors, use `Ctrl+F`, and act quickly; movement adds friction. |
| Visual essay, feature story, editorial highlights | **Light CSS `view()` or subtle threshold reveal** | Supports pacing without pinning the reader or loading heavy media. |
| Product teardown, mechanical cutaway, map progression, step-by-step visual transformation | **Scroll-scrubbed sticky stage** | Scroll position maps directly to visual state so readers advance, pause, or rewind at their own speed. |
| Interactive turntable, lens inspect, subtle depth accent on desktop | **Pointer or drag-linked (bounded)** | Direct control on demand; must fall back cleanly to tap/slider/still on touch devices. |
| Narrated explainer, interview, sound-bearing demo, anything over ~5–8 seconds of continuous action | **Clock-driven play-button video** | Speech and timed beats need a real player with play/pause, scrubber, poster frame, captions, and no autoplay. |

When a stakeholder asks for scroll-linked chapters on a reference or transactional screen, keep that surface static and offer crisp typography, fast response, sticky navigation with clean anchor offsets, or a separate launch story page instead.

## Sticky-stage architecture

A durable scrollytelling band separates **the stage** (one sticky visual frame) from **the narrative track** (scrolling prose steps beside or over it):

- **One focal change per beat.** Each step should alter one legible variable—a highlighted component, an exploded layer, a map zoom, or a callout—not swap layout, palette, and subject simultaneously.
- **Visible base markup.** Write the stage and every beat as normal, readable HTML in document order. Never hide steps at `opacity: 0` waiting on JavaScript; if scripts fail or styles degrade, the reader still gets the full sequence.
- **Sticky ancestor check.** `position: sticky` stops working whenever any ancestor sets `overflow: hidden`, `overflow: auto`, or `overflow: scroll` on either axis. Use `overflow-x: clip` on page wrappers to prevent accidental horizontal overflow without creating a scroll container.
- **Alignment and clearance.** Set `align-items: start` on a CSS Grid row holding a sticky stage so the stage does not stretch to the full track height (a stretched element has zero room to stick). Leave top clearance under any fixed header (`top: 4rem; max-block-size: calc(100svh - 5.5rem)` as a starting point).

## Sizing scroll runway and beat ranges

Scroll distance controls pacing. Too little runway makes beats flash past on one trackpad flick; too much creates tiring "dead scroll" deserts where nothing seems to happen.

- **Starting-point desktop runway:** roughly **70 to 120 `svh` per beat**, depending on reading length (shorter captions toward 70–85 `svh`; denser diagrams or two-paragraph steps toward 100–120 `svh`). Keep a single pinned sequence to roughly **3 to 6 beats** before returning to normal document flow, or break longer stories into separate chapters.
- **Entry, dwell, and exit ranges.** Map each beat's normalized progress (`0.0` to `1.0`) into three deliberate bands rather than shifting continuously from start to finish:
  - **Entry (`0.00–0.20`):** visual transitions into the beat's target state.
  - **Dwell (`0.20–0.80`):** visual holds steady (or moves only subtly) while the reader reads the step's text.
  - **Exit (`0.80–1.00`):** visual prepares or hands off cleanly to the next beat.
- **Continuous scrubbed visuals** (such as a mechanical watch movement opening across 4 beats) still benefit from brief dwell plateaus at each key state so readers do not have to hunt for a single pixel of scroll to inspect a detail.

## Orientation, navigation, and native scroll integrity

Readers inside a pinned sequence lose track of how far they have gone unless the layout keeps them oriented:

- **Chapter anchors and progress.** Provide a compact, clickable step list or chapter rail (`<a href="#beat-2">`) so readers can see where they are and jump straight to any beat.
- **Anchor offset clearance.** Apply `scroll-margin-top` to every beat target (or `scroll-padding-top` on `html`) equal to the sticky header height plus a small breathing gap (e.g., `1rem`), so hash links, table-of-contents jumps, and footnote links never tuck headings behind fixed chrome.
- **Find-in-page and keyboard parity.** Keep every beat's text in the DOM at full layout height (never virtualized off-screen or locked behind `display: none` tabs inside a scroll story) so `Ctrl+F`, `Space`/`PageDown`, and screen readers reach every sentence naturally.

## Adapting scrollytelling to phones

Desktop side-by-side sticky layouts rarely survive a 390px viewport unchanged:

- **Trim runway sharply or unpin.** A 500–900 `vh` desktop runway feels endless under thumb scrolling. On narrow viewports, either compact the sticky visual into a modest top band (e.g., `32–40svh`) with short beats (`55–75svh`) or **unpin cleanly** into a normal stacked sequence where each beat pairs directly with its keyframe still.
- **Never block reading behind full-height sticky media.** If text scrolls over a full-screen sticky stage on mobile, ensure opaque or high-contrast backing cards (`>= 4.5:1` contrast) and comfortable vertical breathing room between cards.
- **Reduced-motion collapse.** Under `prefers-reduced-motion: reduce`, unpin tall runways (`min-block-size: auto`) or switch to clean static/stepped states (with optional Previous/Next or chapter buttons) so readers read straight through without empty scroll spacers.
