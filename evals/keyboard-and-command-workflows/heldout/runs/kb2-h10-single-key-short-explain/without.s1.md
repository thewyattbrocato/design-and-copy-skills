**Voice control:** Dictation sends letters outside text inputs, accidentally triggering reply, mute, or label actions.

**Screen readers:** Single letters collide with browse-mode navigation (e.g., `r` radio buttons/regions, `l` lists, `m` frames), hijacking navigation or swallowing shortcuts.

**Minimum fix (WCAG 2.1.4):** Ignore shortcuts in editable fields, plus at least one:
- Offer a toggle to disable them or remap with a non-printable modifier (`Ctrl`, `Alt`, `Meta`).
- Use a modifier instead (avoid bare `Shift` and browser conflicts).
- Trigger each only when its control has focus.
