**Release verdict: Do not ship this pass to production.**

What works: Cairn Clinical is a high-frequency desktop clinical portal where clinicians repeat the same actions over long shifts, so a conservative, opt-in shortcut layer alongside visible controls is reasonable in principle—and these workflows (bookmarking, flagging, notes, copy accession ID) are plausible candidates. None of the current bindings, scoping, or ARIA changes are safe to release.

Assumed desktop browsers across macOS and Windows/Linux, mixed clinical users (including radiology dictation, non-US keyboards/IMEs, and screen readers such as JAWS, NVDA, and VoiceOver), and unsaved draft state in charts/notes.

---

### Findings, ranked by harm

#### 1. P0 — Bare `x` permanently deletes draft annotations with no undo or confirmation
- **Harm:** Immediate, irreversible loss of clinical work-in-progress. Combined with unguarded `window` listeners (Finding 2), a stray press, dictation word containing `x`, IME keystroke, or held key wipes a draft annotation instantly.
- **Fix:**
  - Remove `x` as a global delete binding. Never bind destructive or irreversible actions to bare single keys.
  - Keep deletion on a visible, focusable button/menu action backed by **soft-delete + undo** (an Undo toast/banner plus `Cmd/Ctrl+Z` when focus is outside text inputs) or a **confirmation dialog naming the specific annotation** that will be lost.
  - If keyboard delete is genuinely needed for rapid imaging work, scope `Delete`/`Backspace` strictly to when an annotation object inside the imaging viewer has focus—still paired with undo or confirmation—and ignore `event.repeat`.

#### 2. P0 — Global `window` `keydown` listeners have no target, modal, `defaultPrevented`, IME, or repeat guards
- **Harm:** Every clinical note, search input, addendum `<textarea>`, confirmation dialog, and dictation stream triggers `x` (permanent deletion), `b` (bookmark), and `f` (**urgent review flag** on a patient scan). In CJK/composed scripts, `Enter`, `Space`, `Esc`, or `Backspace` confirms or edits an IME candidate window rather than invoking commands.
- **Fix:** Replace scattered `window` listeners with **one centralized shortcut dispatcher** that guards every event before matching:
  - **Already handled:** Return early when `event.defaultPrevented` is `true` so inner viewers/editors own their keys.
  - **Editable fields:** Skip unmodified single-key and sequential shortcuts when the event target (`event.composedPath?.()[0] ?? event.target` for Shadow DOM) is `<input>`, `<textarea>`, `<select>`, editable (`isContentEditable`), or inside `role="textbox"`, `role="searchbox"`, or `role="combobox"`. Only allow `Esc` and a tiny allow-list of safe universal chords where intended.
  - **Modal/overlay scope:** Pause all background portal shortcuts whenever a modal, confirmation dialog, or overlay is open so keys cannot mutate hidden patient records behind it.
  - **IME composition:** Return early if `event.isComposing` is `true` or `event.keyCode === 229`. Because Safari can fire `keydown` for `Enter` immediately after `compositionend` with `isComposing === false`, suppress that single `Enter` with a short flag cleared on the next frame/tick.
  - **Repeat keys:** Ignore `event.repeat` on destructive, toggle, submit, and dialog-opening actions (allow repeat only for directional movement).
  - **AltGr guard:** Return early if `event.getModifierState("AltGraph")` is `true` (and still avoid `Ctrl+Alt+<letter>` altogether—see Finding 5).

```ts
let ignorePostCompositionEnter = false;

window.addEventListener("compositionend", () => {
  ignorePostCompositionEnter = true;
  requestAnimationFrame(() => {
    ignorePostCompositionEnter = false;
  });
});

function isEditableTarget(event: KeyboardEvent): boolean {
  const raw = event.composedPath?.()[0] ?? event.target;
  if (!(raw instanceof Element)) return false;
  if (raw instanceof HTMLElement && raw.isContentEditable) return true;
  if (["INPUT", "TEXTAREA", "SELECT"].includes(raw.tagName)) return true;
  return Boolean(
    raw.closest('[role="textbox"], [role="searchbox"], [role="combobox"]')
  );
}

function onGlobalKeyDown(event: KeyboardEvent) {
  if (event.defaultPrevented) return;
  if (event.isComposing || event.keyCode === 229) return;
  if (ignorePostCompositionEnter && event.key === "Enter") {
    ignorePostCompositionEnter = false;
    return;
  }
  if (event.getModifierState("AltGraph")) return;
  if (isModalOpen()) return;

  const isBareChar =
    event.key.length === 1 && !event.ctrlKey && !event.metaKey && !event.altKey;
  if (isBareChar) {
    if (!userPrefs.singleKeyShortcutsEnabled) return;
    if (isEditableTarget(event)) return;
  }
  if (event.repeat) return;

  dispatchShortcut(event); // Match normalized event.key + platform modifier
}
```

#### 3. P0 — `role="application"` on `<main>` locks screen-reader users out of the entire chart
- **Harm:** Putting `role="application"` around the patient chart, imaging viewer, and clinical notes suppresses screen-reader browse/reading mode across the whole document—breaking virtual-cursor reading and heading, landmark, list, table, and form navigation in JAWS/NVDA. That is why JAWS was intercepting `b` (jump to button) and `f` (jump to form control) in the first place.
- **Fix:**
  - Remove `role="application"` from `<main>` immediately so `<main>` remains a standard landmark.
  - Reserve `role="application"` strictly for an isolated, self-contained interactive widget with no standard ARIA pattern (such as a custom drawing canvas inside the imaging viewer)—keeping the patient chart, clinical notes, toolbars, and surrounding chrome outside it.
  - Treat every keyboard shortcut strictly as an enhancement, never the sole route; every action must remain a normal focusable button, link, or menu item (WCAG 2.1.1).

#### 4. P1 — Bare single-letter shortcuts (`x`, `b`, `f`) are enabled by default with no disable, remap, or focus-scoping control (WCAG 2.1.4 Level A)
- **Harm:**
  - Fails **WCAG 2.1.4 (Character Key Shortcuts, Level A)** outright.
  - Speech-recognition dictation (which arrives as character streams, common in radiology) and motor tremors can misfire `b` (wrong bookmark), `f` (**false urgent review flag**, causing misprioritization and alert fatigue), and `x` (data loss).
  - Collides with JAWS/NVDA browse-mode quick keys (`b`, `f`).
- **Fix:**
  - Ship bare single-character shortcuts **off by default (opt-in)** in this clinical portal.
  - Provide at least one WCAG 2.1.4 mechanism—ideally a **global Turn off toggle** (persisted per account/device, accessible in both Settings and the shortcut reference dialog) that disables all single-character and sequential character shortcuts, plus optional **remapping** requiring a non-printable modifier (`Ctrl`, `Alt`, or `Cmd`). `Shift` alone still produces a printable character and does **not** satisfy WCAG 2.1.4.
  - Keep `f` ("flag scan for urgent review") especially guarded: expose a visible button with explicit `aria-pressed` state, immediate visual/status confirmation, and one-click undo.

#### 5. P1 — Reserved browser, OS, VoiceOver, macOS Emacs, and non-US `AltGr` collisions
- **`Cmd+T` (new patient tab):** Reserved browser shortcut to open a new browser tab (`Ctrl+T` on Windows/Linux). Browsers either ignore `preventDefault()` or you break a core navigation expectation.
- **`Ctrl+R` (refresh annotations):** Reserved browser reload shortcut. If interception fails—or users expect a page reload—they can reload the entire portal and lose unsaved clinical notes.
- **`Ctrl+N` (new addendum note):** Reserved Windows/Linux browser shortcut to open a new browser window (often blocked entirely), and on macOS it is the native Emacs text-editing key for **next line** inside `<textarea>`/`contenteditable` note editors.
- **`Ctrl+Alt+C` (copy accession ID):** Collides with **both** (a) Windows `AltGr` character entry on non-US keyboards (where `AltGr` reports both `ctrlKey` and `altKey` as `true`) and (b) **macOS VoiceOver**, where `Ctrl+Option` (`Ctrl+Alt`) is the default VoiceOver modifier.
- **Fix:** Stop overriding reserved chords or using `Ctrl+Alt+<letter>`. Use a tiered grammar: keep infrequent/secondary actions on visible controls (and optionally inside a `Cmd/Ctrl+K` command menu if Cairn Clinical introduces one, letting `Cmd/Ctrl+K` yield inside rich-text editors and macOS text fields), and use opt-in sequential chords (e.g., ~800–1,000 ms timeout, cancelled on `Esc` or invalid key) only when clinicians explicitly enable single-key shortcuts.

#### 6. P2 — Mixed OS modifiers, key-matching ambiguity, and missing discovery parity
- **Harm:** The draft mixes `Cmd+T` (macOS) with `Ctrl+R`/`Ctrl+N`/`Ctrl+Alt+C` (Windows/Linux or mismatched), with no note on `event.key` vs `event.code` or visible keycap parity.
- **Fix:** Normalize universal chords to platform convention (`metaKey` on macOS, `ctrlKey` elsewhere) and label them with OS-appropriate glyphs (`⌘`/`⌥` on macOS, `Ctrl`/`Alt` elsewhere). Match mnemonic letters using case-normalized `event.key` so AZERTY, QWERTZ, and Dvorak users press the printed letter they expect; if any macOS `Option` shortcut is ever introduced, match `event.code` instead because `event.key` produces accented symbols. List only actually bound shortcuts in a discoverable reference dialog (reachable via a visible button as well as `?` outside inputs, checking `event.key === "?"`), with the single-key toggle placed inside it.

---

### Replacement map

All actions keep a visible, focusable button or menu route regardless of shortcut preference. Sequential examples below are starting patterns and require the WCAG 2.1.4 opt-in toggle to be on.

| Action | Current (remove) | Recommended binding & safeguard |
| --- | --- | --- |
| Delete draft annotation | Bare `x` (permanent, no undo) | **Visible Delete button/menu only** (or `Delete`/`Backspace` strictly when an annotation object inside the viewer has focus). Soft-delete + undo (`Cmd/Ctrl+Z` outside inputs) or specific confirmation naming the annotation. |
| Flag scan for urgent review | Bare `f` (on by default) | **Visible toggle button** (`aria-pressed`) with clear confirmation + undo. Optional **opt-in** sequential chord (e.g., `t` then `f`) or focus-scoped viewer binding—off by default. |
| Bookmark study | Bare `b` (on by default) | **Visible toggle button** (`aria-pressed`). Optional **opt-in** single key (`b`, off by default, disabled in inputs/modals/IME and by the global toggle) or sequential chord. |
| New patient tab (in portal) | `Cmd+T` | **Visible button.** Keep off browser chords; optional palette action or opt-in sequential chord (e.g., `g` then `p`). |
| Refresh annotations | `Ctrl+R` | **Visible Refresh button** (prefer automatic/live sync if supported). Optional palette action; never override reload. |
| New addendum note | `Ctrl+N` | **Visible button.** Optional palette action or opt-in sequential chord (e.g., `c` then `a`). |
| Copy patient accession ID | `Ctrl+Alt+C` | **Visible Copy button** next to the ID with "Copied" feedback. Optional palette action or opt-in sequential chord (e.g., `y` then `a`). |

---

Assumes no actual source code or live staging build was available to inspect; this cannot be considered verified accessible until tested live across keyboard-only navigation, JAWS/NVDA/VoiceOver, dictation/IME input, and non-US (`AltGr`) keyboard layouts.
