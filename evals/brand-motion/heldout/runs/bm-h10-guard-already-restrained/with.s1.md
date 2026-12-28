**Leave the direction intact — do not jazz it up.** Adding bounce, overshoot, spins, or flourishes would break the heavy-stock, architectural positioning and fail a swap test against a playful consumer stationery brand.

### What works (keep)
- **Movement thesis and trade-off:** Heavy folded stock with a snappy settle and zero elastic bounce is concrete, physical, and honest about reading understated on loud social feeds.
- **Productive vs. expressive split:** `140ms` ease-out for menus/drawers sits cleanly in a fast, quiet utility range (`~100–250ms`), separate from the `1.7s` video ident (`~1.5–3.5s`) and its `750ms` readable hold (`~0.5–1.0s`).
- **Reveal archetype and staging:** A geometric frame mask paired with a separate wordmark beat suits a flat architectural mark without competing elements.
- **Color polarity:** Shipping light, dark, and 1-color SVG plus transparent video covers the core surfaces.

### Tightening checks (worst first)

1. **Fix the ident timeline math and `"at 500ms"` wording.**
   `650ms + 500ms + 750ms = 1.9s`, not `1.7s`, and `"resolves cleanly at 500ms"` leaves three conflicting readings:
   - **Sequential (`1.9s`):** Frame `0–650ms` → wordmark `650–1150ms` → hold `1150–1900ms`. Update total duration to **1.9s** if you want zero overlap.
   - **Overlapped (`1.7s`, recommended):** Frame `0–650ms`, wordmark *starts* at `500ms` and finishes at `950ms` (`450ms` reveal) → hold `950–1700ms`. Preserves distinct beats and hits `1.7s`.
   - **Finished at `500ms`:** Avoid this—the wordmark would settle *before* the `650ms` frame finishes opening, making the two beats collide.

2. **Resolve `"instant cross-fade"` in reduced motion.**
   `"Instant"` (`0ms` swap) and `"cross-fade"` (brief opacity transition) contradict each other. Pick one exact behavior—either a `0ms` hard cut to the final lockup, or a `≤ 150ms` opacity-only cross-fade with all masks/transforms disabled.

3. **Close two small delivery gaps.**
   - Add a **resting poster frame** (the complete, legible final lockup) as the video thumbnail and static fallback so embeds never pause on a blank frame.
   - Specify an **alpha-capable container/codec** for the transparent video export (e.g., ProRes 4444 or WebM VP9 alpha; MP4 drops alpha) alongside the pre-matted light/dark masters so cuts never flash white/black.
   - For the animated SVG, verify separate frame/wordmark groups, theme-aware color (`currentColor` or CSS custom properties), and `animation-fill-mode: forwards` so the lockup stays visible at rest (plus explicit animated properties instead of `transition: all`).

4. **One quick feel check on wide drawers.**
   `140ms` is crisp for menus and short shifts; if a wide drawer feels abrupt in live testing, let high-travel drawers ease up slightly while keeping menus at `140ms`.

Keep the ident fully readable muted (any optional paper-fold audio cue can land once on the wordmark settle, never autoplayed in UI). Social impact and brand recall are unverified until tested—run a quick muted check with a few real viewers before locking the master.
