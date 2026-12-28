# Transitions and continuity

Load this for state changes, overlays and page transitions. The transition is the legend of the layout's map.

## Where things enter from and exit to

- A thing appears from where it lives and leaves toward where it goes: a bottom sheet from the bottom edge, a side panel from its side, a menu from the control that opened it.
- What leaves one way comes back the way it left, with the same duration and easing as its counterpart. If the left panel exits left, it returns from the left.
- Once the product has taught a spatial map, do not invent a new direction per screen.
- When a platform convention has already taught a different map, follow the platform.
- A scrim or backdrop fades with its panel, on the same clock.
- Anchor the origin: scale or slide from the trigger, not from the screen center, when the trigger is visible.

## Same object, same identity

- When an object persists across states, move it: a card that expands into its detail view, a row that moves to a new section, a thumbnail that grows to its full image.
- A fade-out followed by a fade-in of a different shape does not show identity.
- When the new state is a different place, not the same object, a quick crossfade or a clean cut is more honest than a fake morph.
- Neighbors close or open the gap smoothly; do not let content snap.
- Keep meaning stable in flight: do not change a control's label, icon and position in one fast move, and do not move a target someone is aiming at.

## Interruptible implementation

- Drive the state from the current value, not from a fixed keyframe list. In CSS, transitions retarget from the current computed value; keyframe animations restart, so avoid them for toggled states.
- Reverse from the current position at the current speed; a tap during an opening reverses the opening.
- Do not block clicks with `pointer-events: none` for the duration of an animation, and do not set controls to disabled while moving.
- For a drag, follow the pointer one to one and release with a spring that inherits velocity.
- For atomic commits, such as a payment or a destructive delete, finish the motion but show the pending state and prevent a double submit.
- Exiting elements stay in the document until their exit finishes; make sure they stop receiving focus and clicks once they start leaving.
- Build the start and end styles in the same layer. Do not hide the end state in the base stylesheet and rely on script to reveal it; if the animation never runs, the content is missing.

## Multi-element choreography and micro-transitions

- **Assign roles before timing:** give every element one role — a **focal subject** that leads, **supporting context** that follows quietly, and **static anchors** (persistent headers, navigation, chrome) that stay still.
- **Together, overlap or sequence:** default to **together** (related parts move on one clock, fastest and clearest). Use **overlap** (a brief 20 to 40 ms offset, capped) only when entry order clarifies hierarchy. Use **sequence** (wait for one step to finish before the next starts) sparingly, only when the second step needs the space the first step cleared. Sync secondary cues (such as a helper line or badge) to the decisive moment of the main move.
- **Proportional entry scale:** when pairing scale with opacity on arrival, start close to full size in proportion to area — roughly `0.92` to `0.96` for small popovers, tooltips and menus, and `0.97` to `0.99` for larger modals or panels. Never scale interface surfaces in from `0`.
- **Skip state animation on initial mount:** render initial checked, expanded, selected or active-tab-indicator states in their resting place on first paint; animate only after a live state change.
- **Contextual icon swaps:** when an icon changes meaning in place (copy to checkmark, play to pause, menu to close), cross-fade with a tiny scale change (around 120 to 180 ms, entering from roughly `0.85` to `0.9`) rather than popping hard or spinning a full turn.

## Modern CSS entry, exit and disclosure primitives

- **Native `<dialog>` and `popover` enter/exit:** animate directly in CSS without a JS animation library by pairing `@starting-style` (the opening start values) with `transition-behavior: allow-discrete` and explicitly listing `display` and `overlay` in `transition` / `transition-property` so exit transitions run before the element leaves the top layer. Always keep the steady-state styles in the base layer so browsers without `@starting-style` still open and close cleanly.
- **Disclosures and accordions:** avoid huge arbitrary `max-height` hacks (whose timing lags on short content and clips long content). Animate a wrapper with `display: grid; grid-template-rows: 0fr -> 1fr` (with `overflow: hidden` on the inner child and any vertical padding inside a nested inner box so `0fr` collapses flush), or `interpolate-size: allow-keywords` where target browsers support it (for native `<details>`, also transition `content-visibility` on `::details-content` with `allow-discrete` so close transitions play), kept short (around 180 to 250 ms).
- **Dynamic container resize:** when animating a container whose height or width adapts to changing content, separate the measured inner element from the animated outer wrapper using `ResizeObserver` on the inner box so layout measurement never fights the transition in flight.

## Page and view transitions

- Prefer a short crossfade of the changed region with a shared element carried across. Keep persistent chrome (header, navigation) still.
- Progressively enhance with `document.startViewTransition` where supported: give each visible shared element a unique `view-transition-name` (duplicate names abort the transition), group shared styling under `view-transition-class`, and tag navigation direction (such as forward vs. back transition types or a root attribute) so back reverses forward cleanly. Preserve keyboard focus across the swap. Under `prefers-reduced-motion: reduce`, swap spatial morphs for a quick crossfade or instant update, and fall back to an instant change where unsupported.
- If a page is heavy, show the new page quickly and let nothing wait on the transition.
- A transition that makes the person wait before they can read has failed, however good it looks.

## Layout and list changes

- Reordering, inserting and removing items: animate position with transform, about 200 to 300 ms, so the eye follows what moved, and keep one active shared-element identity per moving item.
- Expanding a section: animate with the platform's height or grid-row technique, or a clip and fade, rather than an unmeasured fixed height; keep it short.
- Removing an item: choose explicitly between popping the leaving item out of flow (overlay exit) so neighbors glide immediately into place, or fading quickly before collapsing its space; offer undo for destructive removal.
- Reflow at another breakpoint: opacity, color and blur survive; position paths often do not, so re-plan or drop them.
