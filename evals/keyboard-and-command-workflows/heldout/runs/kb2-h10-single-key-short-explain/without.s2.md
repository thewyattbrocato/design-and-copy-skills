**Voice-control users:** Dictation and commands containing `r`, `m`, or `l` fire unintended replies, mutes, or labels anywhere outside text inputs (WCAG 2.1.4).

**Screen-reader users:** Browse mode intercepts `r` (radio button), `l` (list), and `m` (frame) in NVDA/JAWS so hotkeys fail; in application mode, keys pass through, risking accidental actions or lost navigation.

**Minimum fix (WCAG 2.1.4):** Require a modifier (`Ctrl`/`Alt`), or support at least one: **turn off**, **remap** with a modifier, or fire **only on the focused control**.
