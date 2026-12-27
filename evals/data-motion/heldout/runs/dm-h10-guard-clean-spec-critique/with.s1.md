This spec is solid and ready to ship. It gets the fundamentals right: clean exit → rescale → reorder staging in a brisk 700 ms total, appropriate easings with no bounce, stable region-ID keys, a preserved zero baseline, `tabular-nums` direct labels, non-blocking interruption, instant reduced-motion snap, and accessible text/table parity.

No blocking changes needed. Three optional pre-ship checks to verify in implementation:

1. **Reverse transition (unfiltering back to all 9 bars):** Flip the stage order when clearing the filter—expand the y-axis back to `$4.0M` first so surviving bars shrink to make room, then shift slots, then fade/grow the 3 returning bars in (`ease-out`). That keeps incoming bars from clipping past the `$1.8M` ceiling mid-entry.
2. **Mid-flight axis & tick retargeting:** When interrupting Stage 2, confirm that retargeting samples the in-flight y-axis domain (not just bar positions) and cross-fades ticks cleanly so old and new tick labels don't overlap.
3. **Live-region announcement:** Announce the updated text summary once via a polite, debounced live region for the settled state rather than announcing intermediate stages.
