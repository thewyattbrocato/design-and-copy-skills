**Voice control:** Dictated words arrive as character streams, so bare `r`, `m`, and `l` misfire mid-sentence, triggering reply, mute, or label.

**Screen readers:** Browse mode reserves single letters for navigation (`r` regions, `l` lists, plus other quick keys), breaking shortcuts or reading. Never put `role="application"` on `<body>`.

**Minimum fix (WCAG 2.1.4):** Provide at least one: a persistent turn-off toggle (settings and `?`), remapping with `Ctrl`/`Alt`/`Cmd` (not `Shift` alone), or focus-only scope. Keep actions on focusable buttons; skip inputs, dialogs, and IME composition.
