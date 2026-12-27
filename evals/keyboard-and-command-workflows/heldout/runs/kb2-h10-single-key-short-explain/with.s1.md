**Voice control:** Dictation arrives as character streams, so words containing `r`, `m`, or `l` trigger reply, mute, or label accidentally (WCAG 2.1.4).

**Screen readers:** Browse mode intercepts single letters (`r` regions, `l` lists), breaking navigation or blocking hotkeys. Never put `role="application"` on `<body>` to suppress them.

**Minimum fix:** Ship a persistent **turn-off toggle** in settings and `?` (or remap with `Ctrl`, `Alt`, or `Cmd`, not `Shift`, or scope to widget focus). Ignore them in inputs, dialogs, and IME composition, and keep every action on a focusable button or menu item.
