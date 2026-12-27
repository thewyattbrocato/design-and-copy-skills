**Voice control:** Dictation enters speech as character streams, so ordinary words misfire `r`, `m`, and `l` (WCAG 2.1.4).

**Screen readers:** Browse mode intercepts bare letters (such as `r` for regions and `l` for lists), conflicting with navigation or blocking the shortcut. Never put `role="application"` on `<body>`.

**Minimum fix:** Provide at least one WCAG 2.1.4 safeguard: a persistent off toggle, remapping with `Ctrl`/`Alt`/`Cmd` (not `Shift` alone), or focus-only scoping. Keep each action on a focusable control, skip inputs, dialogs, and IME composition, and keep sending or deletion off bare keys.
