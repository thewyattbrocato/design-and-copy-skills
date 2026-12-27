This is solid and ready to ship as specified—no blocking changes needed.

It gets all the fundamentals right:
- **Staging & pacing:** Exit → rescale → sort in `700 ms` total separates the scale change from the rank reorder so the y-axis drop from `$4.0M` to `$1.8M` doesn't disguise itself as growth.
- **Identity & honesty:** Stable region IDs preserve object constancy, the zero baseline stays intact, `tabular-nums` prevents digit jitter, and the easing curves (`ease-in` exit, `ease-out` rescale, `ease-in-out` reorder) avoid bounce or overshoot.
- **Control & accessibility:** Mid-flight cancellation/retargeting keeps the toggle responsive, `prefers-reduced-motion: reduce` snaps cleanly to the accurate final state, and the text summary plus data table preserve non-motion parity.

**Optional pre-ship verification checks (not rework):**
1. **Reverse transition (unfiltering back to all 9 bars):** Confirm that when the 3 bars re-enter and expand the y-axis back to `$4.0M`, the axis rescales *first* (rescale → reposition → enter) so returning bars don't clip past the top of the plot.
2. **Mid-flight unfilter edge case:** Test toggling back during Stage 1 (while the 3 bars are fading/collapsing) to ensure exiting elements are restored cleanly by their region ID without duplicate nodes or stuck opacity.
3. **Live parity check:** Verify the direct bar labels, updated text summary, and underlying data table all match source rounding in both the animated end state and the reduced-motion snap.
