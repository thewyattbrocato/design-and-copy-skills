- **Back arrow:** **Flip** — encodes directional navigation flow.
- **Reply arrow:** **Flip** — encodes message/reading direction.
- **Checkmark:** **Do not flip** — universal asymmetric convention; mirroring looks broken.
- **Clock:** **Do not flip** — time moves clockwise everywhere.

**The rule:** Never apply a blanket `scaleX(-1)` to all icons in RTL. Make mirroring opt-in: flip **only** icons that represent reading order, navigation flow, or text/layout alignment (Back, Forward, Reply, Indent, lists). Leave checkmarks, clockwise time, media playback controls, and non-directional objects unflipped.
