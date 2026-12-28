**Don't jazz it up.** This spec is already cohesive and fits an architectural stationery shop—adding bounce, glow, or extra flourishes would fight the brand and make it feel generic.

### What works
- **Metaphor and trade-off:** "Crisp folded heavy stock" with a snappy, zero-bounce settle is concrete, fits Folio Nine, and would feel wrong on a playful consumer mark. Naming "less bubbly on social" as an accepted trade-off is honest and deliberate.
- **Productive vs. expressive split:** Fast `140ms ease-out` UI motion stays out of the way of everyday clicks (just keep drawer travel short so 140ms stays crisp rather than abrupt), while the longer ident is kept strictly for video end cards.
- **Readable ident posture:** A single geometric mask archetype, light/dark matte parity, a `750ms` hold, and restrained SVG/video exports are the right baseline.

### What to fix (worst-first)
1. **Ident timing math doesn't match `1.7s` (fix before handoff):** `650ms + 500ms + 750ms = 1.9s`, not `1.7s`. "Wordmark resolves cleanly *at* 500ms" is also ambiguous between a 500ms duration and a 500ms start offset. Lock exact start/end timestamps with the mark and wordmark on separate beats:
   - **Keep `1.7s` (200ms overlap):** square frame mask `0–650ms`, wordmark `450–950ms` (500ms), full lockup hold `950–1700ms` (750ms).
   - **Or run sequentially (`1.9s` total):** square frame mask `0–650ms`, wordmark `650–1150ms`, full lockup hold `1150–1900ms`.
2. **Tighten reduced-motion wording and export details (two small checks):**
   - **"Instant cross-fade"** contradicts itself—pick either a hard `0ms` snap to the final lockup or a brief `<= 150ms` opacity fade (no mask wipe or shift) under `prefers-reduced-motion`.
   - **Delivery loose ends:** include a static **final-lockup poster frame** (so thumbnails and fallbacks never show a blank frame), and clarify whether "transparent video matte" means an alpha-channel export (e.g., ProRes 4444 or WebM with alpha) or a separate luma matte. For the animated SVG, ensure themeable color (`currentColor` or CSS custom properties) and explicit properties (`transform`, `opacity`, `clip-path`) instead of `transition: all`.

Lock the timestamps and clean up those two phrases, and the spec is ready to ship—no decorative motion needed. Before publishing, do a quick muted playback check with a few viewers to confirm the wordmark reads comfortably in the `750ms` hold (and keep any optional fold/paper audio strictly non-essential).
