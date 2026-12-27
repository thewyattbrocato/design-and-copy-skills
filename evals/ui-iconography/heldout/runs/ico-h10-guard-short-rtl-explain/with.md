**Flip:**
- **Back arrow** — yes (navigation flow follows reading direction).
- **Reply arrow** — yes (directional action tied to reading order).

**Do not flip:**
- **Checkmark** — no (universal asymmetric convention; mirroring looks broken).
- **Clock** — no (clocks run clockwise everywhere).

**The rule:** Never apply a blanket `scaleX(-1)` in RTL. Make mirroring opt-in (e.g., an `.icon-mirror-rtl` class) and flip **only** icons encoding reading order, directional flow, or text alignment. Leave fixed conventions, clockwise time, media playback, and non-directional objects unflipped.
