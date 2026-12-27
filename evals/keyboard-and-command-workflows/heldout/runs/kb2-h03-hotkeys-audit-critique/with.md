**Scope & assumption:** Assuming Cairn Clinical is a repeat-use desktop web portal running across macOS and Windows workstations, with mixed clinician workflows including speech dictation, screen readers, IME input, and non-US keyboards.

**What works:** Dense, repeat desktop chart and imaging review justifies a restrained shortcut layer, and the contractor tested with JAWS before release. Nothing in the current listener setup or binding map is safe to ship to production as written.

---

### Findings (ranked worst-first by clinical and accessibility harm)

#### 1. Release blocker — Bare `x` permanently deletes a draft annotation with no undo or confirmation
- **Harm:** A single stray keypress, speech-dictated `"x"`, held key repeat, or typing inside an unguarded field can permanently erase clinical work product (draft findings on a patient scan). In triage workflows, `x` is also conventionally mapped to toggling row selection, increasing accidental deletion risk for experienced keyboard users.
- **Fix:**
  - Remove `x` as a delete binding immediately; never put destructive or irreversible actions on a bare single key.
  - Trigger permanent deletion only from a visible focusable menu/button or palette entry.
  - Add either reversible Undo (soft delete/trash with recovery) or a confirmation dialog naming the specific annotation being deleted.
  - When a selected annotation is removed, move focus deterministically to the next remaining annotation, else the previous one, else the list container (`tabindex="-1"`) or empty-state control — never `document.body`.

#### 2. Release blocker — Unguarded global `window` `keydown` handlers
- **Harm:** Without checking `event.target`, `event.defaultPrevented`, open modals, IME composition, `AltGraph`, or `event.repeat`, clinicians typing clinical notes, addenda, or searches containing `x`, `b`, or `f` trigger deletions, bookmarks, and urgent-review flags mid-sentence. Confirming a CJK or composed-script IME candidate window fires app commands instead of committing text; inner widgets double-fire; open confirmation dialogs let background shortcuts mutate hidden patient records; and holding a key repeats actions dozens of times.
- **Fix:** Replace scattered `window` listeners with one centralized dispatcher that checks guards in order before matching any binding:
  1. Return early if `event.defaultPrevented` is `true` (an inner viewer or editor already handled the key).
  2. Return early during IME composition: `event.isComposing === true` or `event.keyCode === 229`, plus ignore the single `Enter` `keydown` Safari can fire immediately after `compositionend` with `isComposing === false`.
  3. Return early when `event.getModifierState("AltGraph")` is `true`.
  4. Pause all page shortcuts whenever a modal dialog, confirmation prompt, or overlay is open (the active modal owns `Esc` and traps `Tab`, with background content marked `inert`).
  5. Skip unmodified character/sequential shortcuts whenever `event.target` (or `event.composedPath()[0]` for Shadow DOM) is inside `<input>`, `<textarea>`, `<select>`, editable `[contenteditable]`, or `role="textbox"` / `"searchbox"` / `"combobox"`.
  6. Ignore `event.repeat` on destructive, toggle, flag, submit, or tab/dialog-opening actions (allow repeat only on pure directional cursor movement).

#### 3. Release blocker — `role="application"` on `<main>`
- **Harm:** Wrapping the entire patient chart, imaging viewer, and clinical notes in `role="application"` disables normal browse-mode navigation and quick keys (`h` headings, `d` landmarks, `t` tables, `l` lists, `f` form fields, `b` buttons) across the whole document for JAWS and NVDA users. It sacrifices usability of patient charts and clinical notes just to suppress two conflicting bare-letter shortcuts.
- **Fix:** Remove `role="application"` from `<main>` completely. Never apply `role="application"` to `<body>`, `<main>`, or a page wrapper. Only consider it on a rare, tightly scoped inner widget that has no standard ARIA pattern (such as a custom freehand drawing canvas inside the viewer), keeping all chart data, notes, toolbars, and chrome outside it.

#### 4. High — Bare single-letter shortcuts are on by default with no off switch or remap (WCAG 2.1.4 failure)
- **Harm:** Fails **WCAG 2.1.4 (Character Key Shortcuts, Level A)**. Unmodified `x`, `b`, and `f` misfire for clinicians using radiology dictation/speech recognition (dictated words arrive as character streams), motor-impaired users who brush keys, and screen-reader users in browse mode. Defaulting them **on** in a high-stakes mixed-audience portal amplifies accidental escalations and data loss.
- **Fix:**
  - Default all unmodified single-character shortcuts (and any future sequential chords) to **OFF (opt-in)** in Cairn Clinical.
  - Provide a persisted **Single-key shortcuts** toggle in **both** accessibility/account settings and directly inside a `?` shortcut reference dialog (with a visible help/footer button trigger — do not rely on `?` alone, as punctuation positions vary across non-US layouts).
  - Support **modifier remapping** that requires at least one non-printable modifier (`Ctrl`, `Alt`, or `Cmd`). `Shift` alone still produces a printable character and does **not** satisfy WCAG 2.1.4.
  - Keep every bound action reachable through a standard focusable button, link, or menu item (WCAG 2.1.1). Teach active bindings passively beside their pointer route (menu trailing keycaps and hover+focus tooltips), showing OS-appropriate glyphs (`⌘`/`⌥` on macOS, `Ctrl`/`Alt` elsewhere) with accessible text, and list only actually bound shortcuts inside the `?` guide.

#### 5. High — Bare `b` (bookmark) and `f` (flag for urgent review) collide with screen readers and blur action stakes
- **Harm:** `b` (next button) and `f` (next form control) are core JAWS/NVDA browse-mode quick keys — the exact collision that pushed the contractor toward `role="application"`. In addition, bookmarking a study is low-risk and reversible, whereas flagging a scan for **urgent review** is a high-stakes clinical escalation where an accidental trigger creates alert fatigue or misdirected triage.
- **Fix:**
  - Do not ship global bare `b` or `f` shortcuts by default, and do **not** simply change them to `Ctrl+B` / `Ctrl+F` (`Ctrl+B` and `Ctrl+F` are native Emacs cursor-movement keys inside text inputs on macOS, and `Ctrl/Cmd+B` / `Ctrl/Cmd+F` conflict with rich-text bold and browser find).
  - Expose both as visible focusable buttons/menu items (and palette entries if a command palette exists).
  - For **Flag for urgent review**, provide immediate Undo (and confirmation naming the study and target queue if flagging immediately pages or notifies a care team), and keep it off bare single keys unless explicitly opted in and scoped strictly to the focused study/viewer control.

#### 6. High — Collisions with reserved browser, OS, VoiceOver, macOS editing, and `AltGr` chords
- **Harm:** Overriding platform shortcuts breaks browser navigation, fails silently (browsers often block `preventDefault()` on `Cmd/Ctrl+T` and `Cmd/Ctrl+N`), corrupts non-US text entry, and fights VoiceOver on macOS.
  - **`Cmd+T` (new patient tab):** Reserved browser new-tab shortcut; also lacks stated Windows/Linux parity (`Ctrl+T` is equally reserved).
  - **`Ctrl+R` (refresh annotations):** Reserved browser reload shortcut (`Cmd+R` on macOS). Muscle memory reloads the entire portal and risks losing unsaved notes, or prevents reloading a stuck tab.
  - **`Ctrl+N` (new addendum note):** Reserved browser new-window shortcut (frequently non-interceptable) and macOS native Emacs line-down binding inside text inputs.
  - **`Ctrl+Alt+C` (copy patient accession ID):** Breaks **`AltGr+C`** character entry on Windows European/non-US keyboards (Windows sets both `ctrlKey` and `altKey` to `true` for `AltGr`), and clashes with **VoiceOver's default `Ctrl+Option` (`VO`) modifier** on macOS.
- **Fix:** Release all four chords immediately. Keep infrequent or record-level commands on visible controls / palette rather than inventing obscure modifier combos, and match `event.key` (case-normalized) for mnemonic letters on AZERTY/QWERTZ/Dvorak layouts (reserving `event.code` only for positional keys or macOS `Option` chords where `event.key` emits accented symbols). Verify any custom replacement chord across macOS, Windows, Linux, major browsers, VoiceOver/JAWS/NVDA, and non-US layouts before re-binding.

---

### Recommended action map before release

| Current binding | Action | Verdict & replacement |
| --- | --- | --- |
| `x` | Permanently delete draft annotation | **Remove.** Menu/button/palette only + Undo (soft delete) or named confirmation dialog; never a bare key. |
| `b` | Bookmark study | **Remove from global default.** Visible button/menu/palette; optional only if single-key shortcuts are opted in (or scoped to owning widget focus). |
| `f` | Flag scan for urgent review | **Remove from global default.** Visible button/menu/palette with clear Undo / named confirmation if it sends alerts; never a bare global key. |
| `Cmd+T` | Open new patient tab in portal | **Release.** Visible `+ New patient` control / palette (or opted-in sequential navigation like `g` then destination letter, 800–1,000 ms timeout, `Esc` cancels). |
| `Ctrl+R` | Refresh annotations | **Release.** Visible Refresh button / palette (do not move to `Ctrl+Shift+R`, which is browser hard reload). |
| `Ctrl+N` | Open new addendum note | **Release.** Visible button / palette (do not move to `Ctrl+Shift+N`, which is browser incognito window). |
| `Ctrl+Alt+C` | Copy patient accession ID | **Release.** Visible `Copy accession ID` button / palette (keep native `Cmd/Ctrl+C` intact; avoid all `Ctrl+Alt+<letter>` chords). |

---

### Guarded centralized dispatcher pattern

```ts
let suppressPostCompositionEnter = false;

window.addEventListener("compositionend", () => {
  suppressPostCompositionEnter = true;
  requestAnimationFrame(() => {
    suppressPostCompositionEnter = false;
  });
});

function isEditableTarget(event: KeyboardEvent): boolean {
  const path = typeof event.composedPath === "function" ? event.composedPath() : [];
  const raw = (path[0] ?? event.target) as Node | null;
  const el = raw instanceof Element ? raw : raw?.parentElement ?? null;
  if (!el) return false;
  if (el instanceof HTMLElement && el.isContentEditable) return true;
  return Boolean(
    el.closest(
      'input, textarea, select, [contenteditable]:not([contenteditable="false"]), [role="textbox"], [role="searchbox"], [role="combobox"]'
    )
  );
}

window.addEventListener("keydown", (event: KeyboardEvent) => {
  if (event.defaultPrevented) return;
  if (event.isComposing || event.keyCode === 229) return;
  if (suppressPostCompositionEnter && event.key === "Enter") {
    suppressPostCompositionEnter = false;
    return;
  }
  if (event.getModifierState("AltGraph")) return;
  if (hasOpenModalOverlay()) return; // Active modal handles Esc and Tab trapping.

  const hasModifier = event.ctrlKey || event.metaKey || event.altKey;
  const isCharacterKey = !hasModifier && event.key.length === 1;

  // WCAG 2.1.4: block unmodified single-character keys unless explicitly opted in.
  if (isCharacterKey) {
    if (!userSettings.singleKeyShortcutsEnabled) return;
    if (isEditableTarget(event)) return;
  }

  // Match event.key (normalized) for mnemonic letters; check "?" directly regardless of Shift.
  const binding = resolveShortcut({
    key: event.key.length === 1 ? event.key.toLowerCase() : event.key,
    ctrl: event.ctrlKey,
    meta: event.metaKey,
    alt: event.altKey,
    shift: event.shiftKey,
  });
  if (!binding) return;

  if (!binding.allowInsideInputs && isEditableTarget(event)) return;
  if (event.repeat && !binding.allowRepeat) return;

  event.preventDefault();
  binding.run();
});
```

---

*Not tested live:* this audit reviews the reported staging behavior only; before release, run a live pass across macOS and Windows browsers with keyboard-only navigation, JAWS, NVDA, VoiceOver, clinical dictation software, IME composition (including Safari), and at least one non-US `AltGr` keyboard layout.
