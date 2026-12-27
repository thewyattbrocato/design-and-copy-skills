This is already solid and ready to ship. The staged sequence (exit → rescale → reorder) with stable region IDs, zero-baseline preservation, synchronized scale/bar updates, appropriate per-stage easing without bounce, mid-flight retargeting, `tabular-nums` direct labels, `prefers-reduced-motion` instant snap, and accessible summary/table hits all the right marks.

Three small edge cases worth verifying before shipping:

1. **Reverse the stage order when unfiltering:** When toggling *off* Enterprise (returning the 3 bars and expanding the y-axis from $1.8M back to $4.0M), rescale and make room *before* fading the returning bars in so bars taller than $1.8M don't clip above the axis ceiling mid-transition.
2. **Collapse vertically in Stage 1, not horizontally:** If "collapse" shrinks bar height/opacity in place rather than collapsing horizontal slots, surviving bars only shift horizontally once (in Stage 3) instead of jogging sideways twice.
3. **Live-region announcement:** Wire the updated text summary to an `aria-live="polite"` region triggered on filter/sort changes (not on initial load) so screen-reader users get a concise confirmation of the new state.

Beyond those checks, no changes needed.
