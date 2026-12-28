Render the transfer fee schedule as **static, immediately readable, user-controlled text**—remove the 3-second auto-advance, the shrinking progress bar, and the bouncing word-by-word highlights.

### Why the proposed approach fails
- **Auto-advancing financial disclosures yank terms away.** Users need to scan, compare old vs. new numbers, check effective dates, and sometimes copy or screenshot fee changes. A 3-second timer creates artificial urgency on a trust-sensitive update and locks out slower readers, non-native speakers, and assistive-technology users.
- **Word-by-word bouncing breaks scanning and accessibility.** Kinetic word splits are for short beat-synced video hooks, not pricing, fees, or policy notices. Splitting words into animated nodes also risks fragmenting screen-reader output and breaking natural wrapping or connected scripts.
- **A shrinking progress bar signals a countdown, not comprehension.** It pressures users to dismiss or skim rather than understand what they will be charged.

### How to handle the text presentation instead

1. **Show the full change at once in a scannable structure**
   - Lead with a plain-language headline stating what is changing and the **effective date**.
   - Put the actual fees in a compact, static **old vs. new** table or short list so users can compare figures at a glance.
   - Set `font-variant-numeric: tabular-nums` on all fee amounts, percentages, and thresholds so numbers align cleanly.
   - Include a persistent link to the full fee schedule so users can revisit it after closing the modal.

2. **Put pacing entirely in the user's hands**
   - Prefer a **single static view** over multi-slide modals.
   - If the update genuinely requires multiple steps, replace the countdown bar with a static step indicator (e.g., `1 of 2`) and explicit **Back / Next** controls—no auto-advance.
   - End with an explicit user action (e.g., **Got it** or **Acknowledge**), keeping the text stationary until the user chooses to dismiss it.

3. **Keep any motion strictly on the modal shell, never the copy**
   - Render all text visibly in semantic HTML at `t=0` (never `opacity: 0` waiting on JS or staggered word/line reveals).
   - If the dialog container animates in, limit it to a single brief, calm entrance (e.g., ~200–300 ms ease-out fade or small vertical lift) with no bounce.
   - Honor `prefers-reduced-motion: reduce` by removing movement entirely so the notice appears immediately at full contrast.

4. **Preserve contrast and semantic markup**
   - Use standard headings, lists, and table markup with intact phrases (no decorative `<span>` word-splitting).
   - Maintain at least **4.5:1** contrast for body/table text and **3:1** for large display headings.
