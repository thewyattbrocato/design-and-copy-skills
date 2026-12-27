**Voice-control users:** Dictating speech fires `r`, `m`, and `l` outside text fields, triggering unintended replies, mutes, or labels.

**Screen-reader users:** Bare letters collide with browse-mode navigation (`r` radio buttons, `l` lists, `m` frames in NVDA and JAWS)—hijacking navigation or getting swallowed.

**Minimum fix (WCAG 2.1.4, Level A):** Do at least one:
- Allow turning shortcuts **off**.
- Allow **remapping** them with a modifier (`Ctrl`, `Alt`, `Meta`).
- Fire them **only when the target component has focus**.

Also ignore text inputs. Better default: require a modifier (avoids 2.1.4 entirely).
