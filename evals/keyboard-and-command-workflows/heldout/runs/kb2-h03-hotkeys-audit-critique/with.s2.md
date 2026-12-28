**Verdict: hold release.** A repeat-use desktop portal for radiologists and nurses *does* justify a restrained, optional keyboard layer, and keeping draft annotations separate from signed records is the right boundary. Everything else in this first pass introduces unacceptable clinical, data-loss, or accessibility harm.

*Assumption: clinicians use Cairn Clinical on desktop browsers across mixed macOS and Windows workstations, including dictation, assistive technology, and potentially non-US or IME keyboards.*

---

### Findings ranked by harm

#### 1. Critical — Bare `x` permanently deletes draft annotations with no undo or confirmation
- **Harm:** A stray keypress, held key, or dictated word containing “x” permanently wipes clinical work in progress with zero recovery. Combined with Finding 2, typing inside a note or search field can silently destroy a selected annotation.
- **Fix:**
  - Remove `x` as a delete binding immediately. Never put an irreversible or destructive action on a bare single key.
  - Expose deletion through a visible, focusable control (toolbar/menu button). Prefer **soft-delete with an undo toast** (and `Cmd/Ctrl+Z`).
  - If permanent deletion is truly required, show a confirmation dialog naming the specific annotation (e.g., study + finding label, not “Are you sure?”) with focus placed safely on Cancel so an accidental `Enter` cannot confirm.
  - If keyboard deletion of drafts is still needed, bind `Delete`/`Backspace` **only** while the specific annotation item or viewer canvas has focus — never globally — and ignore `event.repeat`.

#### 2. Critical — Unscoped `window` `keydown` listeners with no guards
- **Harm:** Handlers fire while clinicians type notes, search charts, fill out modal dialogs, or confirm CJK/composed IME candidates — silently deleting drafts, bookmarking studies, and triggering **false urgent-review flags** that pollute triage queues. Missing `event.defaultPrevented` double-fires actions already handled by inner controls, and missing `event.repeat` spam-fires toggles and deletes when a key is held.
- **Fix:** Replace scattered listeners with **one centralized `keydown` dispatcher** that checks, in order:
  1. `event.defaultPrevented` (skip already-handled events).
  2. IME composition: `event.isComposing`, legacy `event.keyCode === 229`, and the single `Enter` `keydown` immediately following `compositionend` in Safari.
  3. `event.getModifierState("AltGraph")` (and reject `ctrlKey && altKey` combos).
  4. Active modal/overlay state (pause all background shortcuts while any dialog or confirmation prompt is open).
  5. Editable target via `event.composedPath()[0]` (handles Shadow DOM): `<input>`, `<textarea>`, `<select>`, `isContentEditable`, and `role="textbox" | "searchbox" | "combobox"`. Allow only `Esc` and a tiny explicit allow-list of non-conflicting universal chords if needed.
  6. `event.repeat` (block on destructive, toggle, flag, bookmark, copy, and dialog-opening shortcuts; allow only on directional movement).
  7. Persisted single-key preference (see Finding 4).
  - Match normalized `event.key` for mnemonic letters so AZERTY/QWERTZ/Dvorak users press the printed letter they expect; reserve `event.code` for positional clusters or macOS `Option` combos where `event.key` produces symbols.

#### 3. Critical — `role="application"` on `<main>` breaks screen-reader navigation across the entire chart
- **Harm:** Suppressing JAWS’s `b` and `f` interception by wrapping `<main>` in `role="application"` forces screen readers (JAWS, NVDA) out of browse mode across the whole portal. That breaks heading jumps (`h`), landmarks (`d`/`r`), tables (`t`), lists (`l`), buttons (`b`), form controls (`f`), and normal reading shortcuts across patient charts, imaging metadata, and clinical notes — far worse than `b`/`f` clashing.
- **Fix:**
  - **Remove `role="application"` from `<main>` immediately.**
  - Restore semantic landmarks (`<main>`, `<nav>`, `<region>`) and keep every shortcut action exposed as a standard focusable button, link, or menu item (WCAG 2.1.1 — shortcuts are strictly enhancements, never the sole route).
  - Reserve `role="application"` strictly for a rare, self-contained widget with no standard ARIA pattern (such as an isolated imaging canvas pan/zoom surface), keeping all notes, tables, chrome, and chart content outside it.

#### 4. High — Bare single-letter shortcuts (`b`, `f`, `x`) on by default with no WCAG 2.1.4 safeguard
- **Harm:** Fails **WCAG 2.1.4 (Character Key Shortcuts, Level A)**. Unmodified global letter shortcuts fire on speech-recognition dictation streams (very common in radiology) and accidental key presses for users with motor impairments, triggering unwanted bookmarks and false urgent flags. Bare `b` and `f` also collide with JAWS/NVDA browse-mode quick keys (buttons and form controls).
- **Fix:**
  - Default bare single-character shortcuts to **off (opt-in)** in this high-stakes clinical portal.
  - Provide a persisted **Enable/Turn off single-character shortcuts** toggle in **both** Settings and the shortcut reference dialog (opened from a visible button/menu trigger, and optionally from `event.key === "?"` only when single-key shortcuts are enabled outside inputs — do not hardcode `Shift+/` since `?` moves across non-US layouts).
  - Optionally support **remapping** to require a non-printable modifier (`Ctrl`, `Alt`, or `Cmd` — note that **`Shift` alone still produces a printable character and does not satisfy WCAG 2.1.4**), and/or scope study actions (`b`/`f`) strictly to when the imaging/study viewer has focus.
  - Make urgent-review flagging and bookmarking clearly visible and instantly undoable.

#### 5. High — Reserved browser/OS collisions, `AltGr`/VoiceOver conflict, and mixed `Cmd`/`Ctrl`
- **Harm:**
  - **`Cmd+T` (new browser tab)** and **`Ctrl+N` (new browser window):** Reserved browser shortcuts; browsers often block interception outright (causing broken or inconsistent behavior). `Ctrl+N` is also a native macOS Emacs text-editing key (cursor down one line) inside inputs.
  - **`Ctrl+R` (reload):** Hijacks standard reload muscle memory on Windows/Linux (and conflicts with expectations alongside `Cmd+R` on macOS).
  - **`Ctrl+Alt+C`:** On Windows non-US layouts, **`AltGr` sets both `ctrlKey` and `altKey` to `true`**, breaking character entry and misfiring on foreign names or clinical notes. On macOS, **`Ctrl+Option` is VoiceOver’s default modifier**, so `Ctrl+Alt+C` collides directly with VoiceOver.
  - **Inconsistent OS modifiers:** Mixing `Cmd+T` with `Ctrl+R`/`Ctrl+N` leaves Windows users without `Cmd` and breaks macOS `Cmd` conventions.
- **Fix:** Drop every colliding binding below, normalize primary modifiers per OS when displaying or matching chords (`⌘` on macOS, `Ctrl` elsewhere), and avoid fallback traps (`Cmd/Ctrl+Shift+T/R/N` hit reopen-tab/hard-reload/private-window, `Cmd/Ctrl+Shift+B` toggles the bookmarks bar, `Cmd/Ctrl+Shift+C` opens DevTools element inspector, and `Alt+Shift` toggles Windows keyboard layouts).

---

### Remediation map

| Current binding | Action | Release fix |
| --- | --- | --- |
| `x` | Delete selected draft annotation | **Remove bare key.** Visible button/menu item; soft-delete + undo toast (`Cmd/Ctrl+Z`), or confirmation naming the exact annotation if permanent. Optional `Delete`/`Backspace` only while that annotation/canvas has focus. |
| `b` | Bookmark study | **Visible button/menu item; off bare global keys by default.** Optional opt-in `b` (off by default, persisted toggle, scoped to focused study viewer, skipped in inputs/modals). |
| `f` | Flag scan for urgent review | **Visible button/menu item with instant undo/unflag; off bare global keys by default.** Optional opt-in `f` (same guards as `b`). |
| `Cmd+T` | New patient tab | **Remove `Cmd+T`.** Visible `+ New patient tab` button/menu item. If frequent keyboard opening matters, allow a user-remapped chord or an opt-in sequential chord (e.g., `g` then `p`, gated by the single-key toggle, paused in inputs). |
| `Ctrl+R` | Refresh annotations | **Remove `Ctrl+R`.** Visible Refresh button (ideally paired with background sync/polling); leave browser reload untouched. |
| `Ctrl+N` | New addendum note | **Remove `Ctrl+N`.** Visible `New addendum` button/menu item. Optional opt-in `n` (off by default, same single-key guards) or custom user remap. |
| `Ctrl+Alt+C` | Copy accession ID | **Remove `Ctrl+Alt+C`.** Visible Copy button directly beside the accession ID (plus menu item). Any optional custom remap must reject `Ctrl+Alt` chords. |

Show active shortcuts passively beside their visible button/menu labels using OS-specific glyphs (`⌘` on macOS, `Ctrl` elsewhere) rather than floating keycap clutter.

---

### Centralized dispatcher sketch

```ts
let ignoreNextEnterAfterComposition = false;

window.addEventListener("compositionend", () => {
  ignoreNextEnterAfterComposition = true;
  // Safari can fire Enter keydown after compositionend with isComposing === false.
  setTimeout(() => {
    ignoreNextEnterAfterComposition = false;
  }, 0);
});

function isEditableTarget(event: KeyboardEvent): boolean {
  const target = event.composedPath()[0];
  if (!(target instanceof Element)) return false;
  if (target.closest("input, textarea, select")) return true;
  if (target instanceof HTMLElement && target.isContentEditable) return true;
  return Boolean(
    target.closest('[role="textbox"], [role="searchbox"], [role="combobox"]')
  );
}

function handleKeydown(event: KeyboardEvent) {
  if (event.defaultPrevented) return;
  if (event.isComposing || event.keyCode === 229) return;
  if (ignoreNextEnterAfterComposition && event.key === "Enter") {
    ignoreNextEnterAfterComposition = false;
    return;
  }
  if (event.getModifierState("AltGraph")) return;
  if (isAnyModalOrOverlayOpen()) return;

  const hasNonShiftMod = event.metaKey || event.ctrlKey || event.altKey;
  if (!hasNonShiftMod) {
    // Default false in clinical workspaces (WCAG 2.1.4); always keep a visible toggle + help button.
    if (!userPrefs.singleKeyShortcutsEnabled) return;
    if (isEditableTarget(event) || event.repeat) return;

    const key = event.key.toLowerCase();
    if (key === "?") {
      event.preventDefault();
      openShortcutReference();
      return;
    }

    // Opt-in AND focus-scoped; never bind destructive actions here.
    if (isStudyViewerFocused(event)) {
      if (key === "b") {
        event.preventDefault();
        toggleBookmarkWithUndo();
      } else if (key === "f") {
        event.preventDefault();
        toggleUrgentFlagWithUndo();
      }
    }
    return;
  }

  // Reject AltGr / VoiceOver Ctrl+Alt chords and browser-reserved defaults.
  if (event.ctrlKey && event.altKey) return;
  // Dispatch only vetted, OS-normalized primary-modifier chords (skipping event.repeat on non-movement actions).
}

window.addEventListener("keydown", handleKeydown);
```

---

*Not tested live: this audit is based solely on your staging summary and was not run against Cairn Clinical. Before shipping, execute a live QA pass covering keyboard-only flows, JAWS/NVDA/VoiceOver browse mode, dictation/speech recognition, non-US (`AltGr`) layouts, and IME composition across target browsers and both OSes.*
