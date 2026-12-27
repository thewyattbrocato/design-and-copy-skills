- **Back arrow:** Flip (encodes navigation direction).
- **Reply arrow:** Flip (encodes message flow).
- **Checkmark:** Don't flip (fixed universal convention; mirrored looks broken).
- **Clock:** Don't flip (clocks run clockwise everywhere).

**Rule:** Never apply a blanket `scaleX(-1)` to all icons in RTL. Make mirroring opt-in and flip **only** icons that encode reading order, directional flow, or layout alignment (navigation arrows, reply, indent, lists). Leave fixed conventions, clockwise time, media playback, letters/numbers, and non-directional objects unflipped.
