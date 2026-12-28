# Mechanism diagrams and QA

Animated diagrams—showing how a pipeline, queue, protocol, algorithm, or equation works—help when movement *is* the mechanism (flow, ordering, branching, substitution). They fail when boxes fly in from four corners while a reader is still trying to read the labels. (For deciding whether a static diagram works better inside product onboarding, see `teaching-interfaces`.)

All durations below are **starting points**.

## Progressive diagram choreography

### 1. Build stable scaffolding first

- Show the full resting layout—containers, nodes, directional paths, and concise plain labels—in a calm, muted state **before** moving a single token, pointer, or highlight.
- If the diagram is too large to absorb at once (`> 6–8` nodes), introduce the top-level groups first (or split into two separate diagrams) rather than flying 20 unlabeled shapes onto screen one by one.
- Keep labels attached to their nodes in plain words; avoid numbered keys or a separate corner legend that forces eye ping-pong while motion runs.
- Anchor node positions so the structure does not jump or reflow mid-walkthrough.

### 2. Choreograph one focal beat at a time

Run each step as a short, predictable four-part micro-beat:

1. **Spotlight the active node and outgoing edge** (`~150–250 ms`, `ease-out`): raise contrast on the active node and illuminate the path the item is about to take so the viewer's eye arrives before the motion does.
2. **Move one representative token** (`~300–600 ms`, `ease-in-out`): slide a single labeled item (a packet, request, record, or cursor) smoothly along the edge. Avoid launching five parallel tokens on unrelated branches unless concurrency itself is the concept being taught—and even then, introduce one path first before adding a second.
3. **Show the local outcome** (`~150–250 ms`): display a crisp state badge, inline result label, or highlight at the receiving node (e.g., `Accepted`, `Cache hit`, `Stored`, `Failed — 503`).
4. **Hold to read** (`~1.0–2.0 s` in standalone clips; or pause for user click in interactive widgets): give the reader time to read the short step caption before advancing. Never start the next beat while the viewer is still decoding the last one.

### 3. Keep prior context dimmed, not erased

- After a beat finishes, drop visited nodes and traversed edges to a **dimmed resting contrast**—and optionally leave a faint breadcrumb tint along the path already taken—rather than deleting them from screen.
- Keeping prior structure visible lets readers trace cause and effect, spot how a loop returns to an earlier node, and see where a branch diverged without relying on memory.

### 4. Branches, retries, errors, and compressed time

- **Separate primary and alternate paths without color alone:** Draw the normal/happy path as a solid primary stroke; draw fallback, error, or retry branches with distinct line style (e.g., dashed), clear routing geometry (a dedicated lower or return lane), and an explicit inline label plus icon/badge.
- **Show loops cleanly:** When a failure loops back to an earlier stage, trace the return edge explicitly instead of teleporting the token back to the start. Update a small discrete counter (`Attempt 1 of 3` → `Attempt 2 of 3`) using `tabular-nums` so viewers can tell which pass they are watching.
- **Mark compressed real-world delays:** If a `0.5 s` pause on screen stands in for a `30 s` or `10 min` real-world wait, display a clear clock/delay badge (`Wait: 30 s (compressed)`) and a subtle stepped or filling ring rather than letting viewers think the two steps happen instantaneously.

### 5. Equations, lists, and algorithmic state

- **Anchor unchanged terms:** When rewriting an equation or transforming a data structure, keep unmodified symbols and array indices pinned in place. Fade or shift out only the replaced part, and slide/scale in only the new term.
- **Show comparisons directly:** For sorting or searching steps, highlight the active pair (`compare`) for a brief beat before executing the swap (`move`), keeping index markers visible and using a small arc only when two items pass each other horizontally so neither disappears behind the other.

### 6. Playback controls for interactive explainers and clips

- **Interactive widget (default for docs and articles):** Provide keyboard-accessible **Play / Pause**, **Step Back**, **Step Forward**, direct **step indicators or a scrub bar** (e.g., `Step 2 of 5` with short step titles), and **Replay**. Default to either starting paused on a clear Step 1 with a visible `Play` button, or auto-advancing calmly only when triggered inside the viewport—never trapping the reader in a fast, unpausable loop.
- **Standalone exported clip:** Include a clear opening hold (`~1.5 s`) showing the full labeled diagram and title, clean holds at each beat (`~1.0–2.0 s`), and a closing summary hold (`~2.5–4.0 s`) showing the end state and full traversed path.

## Reduced motion and non-motion parity

Treat motion as an enhancement layered onto a complete, accurate graphic—never the sole carrier of information.

- **Interactive charts (`prefers-reduced-motion: reduce`):** Skip staged sequences, slides, and morphs; snap immediately to the accurate final filtered, rescaled, sorted, or toggled state with updated axes, ticks, and direct labels. Keep focus outlines and brief, non-moving state cues (such as a calm status line).
- **Chart videos and clips:** Do not rely on unpausable autoplay. Ship a meaningful static **poster frame** (the complete final chart or opening annotated frame—never a blank canvas or mid-fade blur), expose native or accessible play/pause/scrub/replay controls, and display a static final chart by default when reduced motion is enabled (still letting the user press Play intentionally).
- **Progressive diagrams:** Under `prefers-reduced-motion: reduce`, replace traveling tokens and loops with either a **click-through static step sequence** (each step snaps straight to its highlighted state and caption) or a **single complete numbered static diagram**—no sliding tokens or pulsing badges.
- **Universal non-motion parity:** Every animated chart includes a concise plain-language takeaway and an accessible underlying data table (or downloadable/expandable table). Every animated diagram includes a concise numbered text walkthrough (and a transcript/captions if narrated).
- **Assistive-technology hygiene:** Use `aria-live="polite"` (debounced, never on every animation frame or 10-second live poll) to announce user-triggered filter changes or active diagram step captions. Mark purely decorative motion elements `aria-hidden="true"`.

## Pre-ship and export QA checklist

### For exported chart and diagram videos

Inspect the **actual exported file** (not just an editor preview) on these exact frames:

1. **Poster / frame 0:** Clear title, units, axes or diagram scaffolding, crisp contrast, zero blank canvas, zero overlapping text.
2. **Each inflection, overtake, or branch frame:** Pause on the frame and confirm the displayed counter, period label, rank order, and callout text match the raw source table to the exact unit and digit.
3. **At least one mid-transition frame:** Confirm no bogus intermediate decimals, no horizontal digit jitter, no colliding direct labels, no bar-baseline truncation, and no misleading intermediate shape or mismatched categorical badge.
4. **Actual-to-forecast or loop boundary frame:** Confirm the visual distinction (`Projected` / dashed / muted) and brief pause read clearly.
5. **Final hold frame:** Confirm the ending chart or diagram is complete, accurate, attributed (`[source]`, `[date]`), readable inside safe margins, and held long enough to finish reading.

### For interactive transitions and live feeds

- **Rapid-toggle interruption:** Click filters, sorts, and view toggles quickly mid-animation; confirm nothing freezes, queues stale jumps, disables the button, or strands a mark mid-flight.
- **Edge-case data:** Test empty filter results, a single surviving point, ties in rank, zero/negative values on a linear-to-log toggle, missing periods, and a sudden 10× outlier.
- **Reduced motion:** Enable `prefers-reduced-motion: reduce` and repeat every toggle, step, and poll; confirm instant accurate states with zero residual morphing, pulsing, or blank charts.
- **Live-feed stability:** Watch several consecutive polls with `1%` noise; confirm no redraw-from-zero, no pulsing, no axis breathing, and that a simulated late correction is visibly flagged.
- **Viewport and performance:** Check narrow/mobile widths for clipped or rotated labels. Prefer `transform` and `opacity` (or batched `<canvas>`/`SVG` updates) over animating layout-triggering properties across large mark sets.

## Compact handoff spec template

Use a concise table so engineers can implement a transition without guessing:

| Stage / Beat | Trigger | Target & Key | Change (`from → to`) | Duration (start) | Easing | Hold | Interruption | Reduced motion |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1. Exit removed | Filter click | Bars (`item_id`) | `opacity 1 → 0`, scaleY | `180 ms` | `ease-in` | `0 ms` | Cancel & retarget | Instant remove |
| 2. Rescale axis | After stage 1 | Y-axis + surviving bars | `0..500 → 0..200`, `tabular-nums` ticks | `240 ms` | `ease-out` | `0 ms` | Sample live domain | Instant final domain |
| 3. Reorder | After stage 2 | Surviving bars (`item_id`) | `translateX` to sorted slot | `300 ms` | `ease-in-out` | `—` | Retarget from current `x` | Instant final slot |
