This is already solid and ready to ship. The three-stage choreography (exit → rescale → reorder) is textbook for preserving object constancy without visual soup, the easings and 700 ms total duration are well-calibrated, zero baseline and `tabular-nums` are respected, and mid-flight interruption plus `prefers-reduced-motion` are handled cleanly.

Only two quick edge cases to verify before shipping:

1. **Reverse path (unfiltering 6 → 9 bars):** Make sure clearing the filter expands the y-axis back to $4.0M (and opens space) *before* the 3 returning bars fade in, so taller bars don't briefly clip against the $1.8M scale.
2. **Live-region announcement:** If the updated text summary is announced to screen readers (`aria-live="polite"`), make sure it fires once for the final filtered/sorted state rather than on intermediate stages.

Otherwise, ship it.
