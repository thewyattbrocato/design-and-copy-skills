# Localization and RTL

Icons feel universal only until they cross language and script boundaries. Two errors show up constantly in international apps: flipping every SVG horizontally in right-to-left (RTL) locales, and relying on region-specific objects, hand gestures, or English-letter puns.

## Right-to-left (RTL) mirroring rules

**Never apply a blanket `transform: scaleX(-1)` to every icon under `dir="rtl"`.** Make mirroring explicitly opt-in (for example, an `.icon-mirror-rtl` utility class or `data-dir-mirror="true"` attribute applied only to directional icons).

### Mirror in RTL (encodes reading order, navigation flow, or text alignment)

- **Navigation & flow arrows:** Back, Forward, Next/Previous page, Enter/Exit, Reply, Forward message, Redo/Undo (when arrows represent linear reading timeline—check local convention for Undo/Redo in creative tools).
- **Text & list layout:** Indent, Outdent, Bulleted list, Numbered list, Align start/end, Sidebar open/collapse (when showing left-vs-right dock edge).
- **Directional progress & movement:** Horizontal progress indicators, slider tracks, and directional step chevrons.
- **Question mark (`?`) in Arabic:** Arabic script uses a mirrored question mark (`؟`), so a bare `?` help icon should mirror in Arabic (though NOT in Hebrew, where `?` does not flip—prefer a locale-aware rule or neutral info/lifebuoy/book symbol if avoiding script-specific forks).

### Do NOT mirror in RTL (fixed conventions, physical asymmetry, or clockwise time)

- **Checkmark (`✓`):** An asymmetric universal convention; flipping it looks broken or confusing.
- **Analog clock, timer, stopwatch, history dial:** Clocks run clockwise everywhere in the world; never reverse clock hands or clockwise refresh/history arrows.
- **Media playback controls:** Play (`▶`), Fast-Forward, Rewind, and Next/Previous track follow physical tape/transport direction left-to-right globally (do not flip Play to point left).
- **Asymmetric real-world objects held or read neutrally:** Magnifying glass (Search), pencil/pen, wrench, scissors, paperclip, padlock, trash can, bell, star, heart, shopping cart (unless explicitly illustrating left-to-right motion).
- **Characters, letters, numbers, and brand marks:** Never mirror embedded letters, digits, or logos.

## Avoiding cultural, regional, and language traps

Replace locally bound metaphors with plain functional shapes that travel across regions:

- **Region-specific infrastructure:** Replace a US rural dome mailbox with a red flag ("Inbox") with an open tray or plain envelope; replace region-specific electrical plugs, traffic signs, or local building silhouettes with generic symbols.
- **Hand gestures:** Avoid thumbs-up, "OK" thumb-and-index circle, waving hands, or pointing fingers—several carry rude or opposite meanings across regions. Use plain checkmarks, badges, or arrows instead.
- **Animals and cultural idioms:** Avoid owls ("smart/wisdom" in English, unlucky or ominous in several cultures), piggy banks, four-leaf clovers, or visual word puns tied to English ("bug" for software defect can be unclear outside developer tools).
- **Currency symbols:** Avoid hardcoding a `$` bill or coin for generic "Cost", "Billing", or "Pricing" in multi-currency apps; use a neutral receipt, price tag, stacked coins without a letter, or swap the currency glyph per locale.
- **Embedded English letters (`B`, `I`, `U`, `A`):** Letters inside formatting icons do not localize cleanly into Arabic, Japanese, or Cyrillic (and must never be mirrored). Where an editor ships globally, either localize the letter glyphs to established locale standards (for example `G`/`I`/`S` in French for Gras/Italique/Souligné, `F`/`K`/`U` in German for Fett/Kursiv/Unterstrichen, or localized CJK/Arabic editor conventions), use abstract typographic visual cues (thick bar, slanted bar, underlined bar), or pair the icon with localized tooltips and labels.
