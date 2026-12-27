Drop the auto-advance, the shrinking progress bar, and the bouncing word-by-word highlights. A transfer fee schedule is financial reference copy that people need to scan, compare, and verify at their own pace—it should be **static and immediately readable**, not timed or animated.

### Why the proposed pattern fails
- **Auto-advancing every 3 seconds** yanks financial terms away before readers can parse numbers, compare old vs. new fees, or check exceptions. A shrinking timer bar adds artificial urgency to a disclosure where accuracy and trust matter.
- **Bouncing word-by-word highlights** destroy scannability (people read fee schedules by jumping to the transfer type and number they care about, not word-by-word in sequence), add motion fatigue, and easily break screen-reader phrasing if words are split into separate elements.

### How to present the fee schedule instead

1. **Render static, immediately visible text**
   - Paint the modal copy as normal semantic HTML at full contrast from `t=0`—no `opacity: 0` reveals waiting on scripts and no per-word or per-line choreography.
   - Keep contrast at or above **4.5:1** for body and table text (**3:1** for large headings).

2. **Structure for fast scanning and comparison**
   - **Headline + effective date:** State what is changing and when it takes effect in the first line.
   - **Structured summary or compact table:** Show each transfer type alongside the previous fee and the new fee (or a short bulleted summary of the key changes). Use `font-variant-numeric: tabular-nums` and right-aligned numeric columns so amounts line up cleanly.
   - **Permanent reference link:** Include a link to the full fee schedule/help article so users can check it again after dismissing the modal.

3. **Give the user full control of pacing**
   - Remove all timers and auto-advancing slides.
   - Prefer a **single scrollable modal** over a multi-slide carousel so all fee changes are visible in one place. If you genuinely need multiple steps, require explicit **Back / Next** clicks.
   - End with a clear, self-paced action (e.g., **"Got it"** or **"Continue"**) rather than an expiring bar.

4. **Restrict motion to the container, not the words**
   - If the modal itself animates in, limit it to a single calm entrance on the dialog container (e.g., a subtle fade or short `8px–16px` rise over ~200–300 ms ease-out), leaving all text inside still.
   - Under `prefers-reduced-motion: reduce`, remove the slide/movement and render the modal immediately at full legibility.
