## Release Verdict: **Block Release**

This implementation has multiple patient-safety, data-loss, and WCAG Level A blockers. Worse, the defects compound: because bare letters (`x`, `b`, `f`) are bound globally on `window` without guards, **normal clinical typing** (e.g., `"bilateral fx"`) can simultaneously delete a draft annotation, bookmark the study, and fire a false urgent-review alert. Adding `role="application"` to `<main>` to silence JAWS then locks screen-reader users out of the entire patient chart and clinical notes.

| Rank | Severity | Issue | Primary Harm |
| :--- | :--- | :--- | :--- |
| **1** | **Critical** | Bare `x` permanently deletes draft annotations with no undo or confirmation | Irreversible loss of diagnostic work from one stray keypress or dictation misfire |
| **2** | **Critical** | Unguarded `window` `keydown` (no target, `defaultPrevented`, modal, IME, modifier, or repeat checks) | Typing, modal interactions, accented/IME input, and held keys silently mutate clinical state |
| **3** | **Critical** | `role="application"` on `<main>` | Disables screen-reader reading/navigation and destroys the `<main>` landmark across charts and notes |
| **4** | **High** | Default-on bare single-letter shortcuts (`x`, `b`, `f`) with no off-switch or remap | WCAG 2.1.4 (Level A) failure; breaks dictation and JAWS/NVDA quick-nav; false urgent escalations (`f`) |
| **5** | **High** | Reserved shortcuts (`Cmd+T`, `Ctrl+R`, `Ctrl+N`, `Ctrl+Alt+C`) | Unreliable browser-blocked chords, accidental reload/data loss, blank tabs/windows, `AltGr`/VoiceOver/NVDA collisions, clipboard clobbering |
| **6** | **Medium–High** | Missing patient/tab scoping, state/RBAC checks, feedback, and auditability | Wrong-patient mutations across tabs, silent failures, and no non-shortcut UI guarantee |

---

## Audit Findings Ranked by Harm & Concrete Fixes

### 1. Irreversible Deletion on `x` Without Undo or Confirmation (Critical)
- **Harm:** Radiologists and nurses reviewing studies in low-light reading rooms routinely bump keys, use dictation tools that emit characters, or mistype words containing `x` (`xray`, `fx`, `bx`, `cxr`, `next`, `approx`). Permanently destroying a draft annotation on a single unconfirmed keypress causes unrecoverable loss of clinical findings.
- **Standards:** Fails **WCAG 2.1/2.2 SC 3.3.4 *Error Prevention* (Level AA)** — deleting user-controllable stored data must be reversible, checked, or confirmed.
- **Concrete Fixes:**
  1. Remove bare `x` for deletion completely.
  2. Bind `Delete` / `Backspace` **only when focus is explicitly inside the annotation/viewer item** (never on `window`), and refuse to delete signed/finalized clinical annotations (allow only amendments/addenda per clinical audit rules).
  3. Change deletion to a **soft delete with Undo**: remove from active view, keep recoverable in a Trash/Discarded state until sign-off or retention purge, show a toast with an **Undo** button + scoped `Ctrl/Cmd+Z`, and announce via `role="status"` (`aria-live="polite"`), e.g., `"Deleted draft annotation 'Left lower lobe nodule' on study ACC-10482. Undo available."` (Do **not** steal focus.)
  4. Require an explicit confirmation dialog for any **permanent purge** (or shared annotation), identifying the exact annotation and study, with non-destructive **Cancel** as default focus and `Escape` cancelling.
  5. Log deletions, restorations, and urgent flags to the clinical audit trail (actor, patient/study ID, timestamp, annotation ID).

---

### 2. Unguarded Global `window` `keydown` Listeners (Critical)
- **Harm:** Every missing check multiplies risk across the entire portal:
  - **Missing `event.target` check:** Typing `x`, `b`, or `f` inside clinical notes, search bars, addendum editors, ARIA comboboxes, or Shadow DOM inputs simultaneously executes destructive/clinical shortcuts.
  - **Missing `event.defaultPrevented` check:** Double-handles keys already consumed by the DICOM viewer, menus, date pickers, or nested widgets.
  - **Missing open-modal check:** Keypresses while a confirmation dialog or critical-result modal is open silently delete/bookmark/flag the study **behind** the modal.
  - **Missing IME composition check:** Breaks CJK, Korean, Vietnamese, and dead-key diacritics (`é`, `ñ`, `ç` in patient/clinician names) by firing shortcuts before a character is committed.
  - **Missing modifier & `event.repeat` checks (implied gap):** Without checking `!ctrlKey && !metaKey && !altKey` on bare keys, chords like `Ctrl+X` (cut), `Ctrl+B` (bold), or `Ctrl+F` (find) can trigger clinical shortcuts. Without checking `!event.repeat`, holding a key cascades repeated deletions, flag toggles, or new tabs/notes.
- **Concrete Fix:** Replace ad-hoc `window` handlers with a **container-scoped, centralized dispatcher** that enforces every guard in order (example in TypeScript below). Mark background regions `inert` (or use native `<dialog>.showModal()`) when modals are open, and scope imaging shortcuts to the viewer wrapper rather than `window`.

```ts
type Shortcut = {
  id: string;
  key: string; // lowercase event.key, e.g. 'delete'
  mods?: { mod?: boolean; shift?: boolean; alt?: boolean; ctrl?: boolean; meta?: boolean };
  scope: 'viewer' | 'workspace';
  requiresSingleKeyOptIn?: boolean;
  allowRepeat?: boolean;
  canRun?: () => boolean; // check active study, draft status, RBAC permissions
  run: (event: KeyboardEvent) => void;
};

const isMac = /Mac|iPhone|iPad|iPod/.test(navigator.platform);

function getEventElement(event: KeyboardEvent): Element | null {
  const raw = typeof event.composedPath === 'function' ? event.composedPath()[0] : event.target;
  if (raw instanceof Element) return raw;
  if (raw instanceof Node) return raw.parentElement;
  return null;
}

function isEditableOrInteractiveForBareKey(el: Element | null, isBare: boolean): boolean {
  if (!el) return false;
  if (el instanceof HTMLElement && el.isContentEditable) return true;
  if (el.closest('[contenteditable]:not([contenteditable="false"])')) return true;
  if (
    el.closest(
      'input, textarea, select, [role="textbox"], [role="searchbox"], [role="combobox"], [role="spinbutton"]'
    )
  ) {
    return true;
  }
  // Avoid breaking type-ahead or key handling inside menus, listboxes, trees, buttons, links
  if (
    isBare &&
    el.closest(
      'button, a[href], [role="button"], [role="menuitem"], [role="option"], [role="treeitem"], [role="listbox"], [role="menu"]'
    )
  ) {
    return true;
  }
  return false;
}

function hasActiveModal(): boolean {
  return Boolean(
    document.querySelector('dialog:modal, dialog[open], [role="dialog"][aria-modal="true"], [role="alertdialog"][aria-modal="true"]')
  );
}

function matchesMods(event: KeyboardEvent, mods: Shortcut['mods'] = {}): boolean {
  const expectCtrl = mods.ctrl ?? (!isMac && Boolean(mods.mod));
  const expectMeta = mods.meta ?? (isMac && Boolean(mods.mod));
  return (
    event.ctrlKey === expectCtrl &&
    event.metaKey === expectMeta &&
    event.altKey === Boolean(mods.alt) &&
    event.shiftKey === Boolean(mods.shift)
  );
}

export function dispatchShortcut(
  event: KeyboardEvent,
  shortcuts: Shortcut[],
  opts: { singleKeyEnabled: boolean; activeScope: 'viewer' | 'workspace' }
): void {
  if (event.defaultPrevented) return;
  // keyCode === 229 and key === 'Process' catch Safari/legacy IME composition ordering quirks
  if (event.isComposing || event.key === 'Process' || event.keyCode === 229) return;
  if (event.getModifierState('AltGraph')) return;
  if (hasActiveModal()) return;

  const el = getEventElement(event);
  if (el?.closest('[inert]')) return;

  const key = event.key.toLowerCase();
  const isBare = !event.ctrlKey && !event.metaKey && !event.altKey;
  if (isEditableOrInteractiveForBareKey(el, isBare)) return;

  for (const s of shortcuts) {
    if (s.scope !== opts.activeScope) continue;
    if (s.requiresSingleKeyOptIn && !opts.singleKeyEnabled) continue;
    if (event.repeat && !s.allowRepeat) continue;
    if (key !== s.key.toLowerCase()) continue;
    if (!matchesMods(event, s.mods)) continue;
    if (s.canRun && !s.canRun()) continue;

    event.preventDefault();
    s.run(event);
    return;
  }
}
```

---

### 3. `role="application"` on `<main>` (Critical)
- **Harm:** Wrapping the entire patient chart, imaging viewer, and clinical notes in `role="application"` forces screen readers (JAWS, NVDA, Narrator) out of browse/virtual reading mode into forms/focus mode everywhere:
  - Clinicians using screen readers **lose arrow-key reading, table navigation (`Ctrl+Alt+Arrows`), and quick-navigation keys** (`H` headings, `T` tables, `L` lists, `K` links, `B` buttons, `F` form fields, `X` checkboxes).
  - It **replaces the `<main>` landmark role** with `application`, breaking landmark jumping (`M` in NVDA/JAWS, VoiceOver rotor).
  - It tells assistive tech the app owns *all* keyboard reading mechanics inside `<main>`, which Cairn does not implement for charts or clinical notes.
  - Note the root cause: JAWS only intercepted `b` and `f` because Cairn shipped bare single-letter global shortcuts.
- **Standards:** Breaks **WAI-ARIA APG `application` role guidance** and undermines **WCAG 1.3.1 / 2.4.1 (Level A)**.
- **Concrete Fixes:**
  1. **Immediately remove `role="application"` from `<main>`.** Keep plain `<main>` so charts, vitals, labs, reports, and clinical notes stay in normal browse mode with a valid `main` landmark.
  2. Never wrap toolbars, forms, notes, or tables in `role="application"`. (Screen readers already auto-switch into forms mode inside `<input>`, `<textarea>`, and `<select>`.)
  3. Only if the **DICOM/imaging canvas itself** requires custom keyboard manipulation (slice scrubbing, pan, zoom, window/level), isolate *just* that canvas container as a focusable widget (`tabindex="0"`, `aria-label="Imaging viewer canvas"`, `aria-describedby` pointing to concise usage instructions). Start with `role="region"` — only add `role="application"` on that narrow canvas element if testing proves JAWS/NVDA browse-mode keys block required canvas interactions, and guarantee `Tab` / `Shift+Tab` always exits cleanly (**WCAG 2.1.2 *No Keyboard Trap*, Level A**).

---

### 4. Default-On Bare Single-Letter Shortcuts (`x`, `b`, `f`) With No Disable or Remap (High)
- **Harm:**
  - **Direct WCAG 2.1/2.2 SC 2.1.4 *Character Key Shortcuts* (Level A) failure:** Bare letter shortcuts must be (a) turn-off-able, (b) remappable using non-printable modifiers (`Ctrl`, `Alt`, `Meta` — `Shift` alone does not satisfy this for printable characters), **or** (c) active only when the target component has focus. Cairn fails all three.
  - **Dictation / voice-control hazard (severe in radiology):** Radiologists heavily use dictation/speech software (e.g., PowerScribe, Dragon Medical, Voice Control). Stray speech recognition hits bare letters and triggers destructive or urgent actions mid-dictation.
  - **JAWS/NVDA quick-nav collisions:** Not just `b` (next button) and `f` (next form field) — **`x` is also next checkbox** in JAWS and NVDA browse mode.
  - **Clinical escalation risk on `f`:** Flagging a scan for urgent review sits on a home-row bare letter with no confirmation, inviting false-positive urgent pages, triage noise, and alert fatigue (masking truly critical scans).
- **Concrete Fixes:**
  1. **Default single-key shortcuts to `OFF` for all clinicians.**
  2. Persist a **Keyboard Shortcuts** settings panel on the clinician's **user profile** (not only `localStorage`, since clinicians roam shared reading-room workstations) containing:
     - Master toggle: **Enable single-key viewer shortcuts** (default `OFF`).
     - Per-command **disable** and **remap** controls accepting `Ctrl`/`Cmd`/`Alt` modifiers (with live conflict detection against browser/OS/AT/AltGr/other portal bindings).
     - **Reset to defaults** button.
     - Note: two-key printable sequences (e.g., `g` then `f`) still fall under SC 2.1.4 and are **not** a workaround unless also toggleable, remappable, or focus-scoped.
  3. **Gate `Flag for urgent review` behind explicit intent:** Even when invoked via button or remapped shortcut, open a lightweight urgency/reason confirmation dialog (or require explicit confirmation before paging/escalating) and expose state with `aria-pressed` (if toggle) plus polite `aria-live` status feedback and audit logging.
  4. Keep an opt-in **Reading-room profile** strictly scoped to the focused viewer canvas with a visible indicator when enabled, so radiologists who want speed can opt in safely without breaking dictation or assistive tech.

---

### 5. Hijacking Reserved Browser, OS, AT, and International Shortcuts (High)

| Current Binding | Why It Fails in Production |
| :--- | :--- |
| **`Cmd+T`** (new patient tab) | Browser-reserved (`Cmd+T` macOS, `Ctrl+T` Windows/Linux). Chrome, Edge, Firefox, and Safari **do not reliably allow web apps to suppress `Cmd+T`/`Ctrl+T`** in normal tabs — opens a blank browser tab, steals focus, or fails silently. Also inconsistent across platforms (macOS `Cmd` while `Ctrl+R`/`Ctrl+N` use Windows `Ctrl`). |
| **`Ctrl+R`** (refresh annotations) | Browser **reload** on Windows/Linux (common hospital workstation OS). If the handler doesn't catch it, reloading wipes unsaved clinical notes, draft annotations, viewer state, and in-portal patient tabs; if `preventDefault()` *does* catch it, clinicians cannot reload a frozen/stale portal. Also collides with terminal/Emacs reverse-search muscle memory. |
| **`Ctrl+N`** (new addendum note) | Browser **new window** on Windows/Linux — typically non-overridable in standard Chrome/Edge/Firefox tabs, splitting clinician attention across windows (wrong-patient documentation risk). On macOS, `Ctrl+N` is native **move down one line** inside text inputs/areas. |
| **`Ctrl+Alt+C`** (copy accession ID) | **`Ctrl+Alt` collides with `AltGr`** on Windows/Linux international layouts (e.g., `AltGr+C` types `©` on US-International or `ć` on Polish/Croatian layouts), silently firing copy and clobbering the clipboard. Also collides with **macOS VoiceOver (`VO` = `Control+Option`)** and **NVDA/JAWS `Ctrl+Alt` commands** (e.g., table navigation). |

- **Concrete Fixes:**
  1. Remove all four bindings immediately. Never `preventDefault()` core browser chords (`T`, `N`, `W`, `R`, `F`, `L`, `C`, `V`, `X`, `P`, `Z`, `+/-`, `0` with `Ctrl`/`Cmd`).
  2. Avoid naive "just add `Shift`" replacements that hit other browser/OS conflicts: e.g., `Ctrl+Shift+B` toggles the **bookmarks bar**, `Ctrl+Shift+T` reopens closed tabs, `Ctrl+Shift+N` opens incognito, `Ctrl+Shift+P` opens Print (Chrome) / Private Window (Firefox), `Ctrl+Shift+R` hard-reloads, `Ctrl+Shift+A` triggers Chrome Tab Search / Firefox Add-ons, `Ctrl+K` focuses the browser search bar in Chrome/Firefox/Edge (verify target hospital policy before using `Cmd/Ctrl+K` for a command palette), and `Alt`+`F/E/V/H/D` opens browser menus / address bar on Windows. Also note `Alt+Shift` alone switches Windows keyboard layouts on some fleet configurations, and Citrix/VDI/RDP sessions commonly intercept OS chords.
  3. Normalize platform modifiers (`mod` = `Cmd`/`⌘` on macOS, `Ctrl` on Windows/Linux) in both matching and UI labels, and ship a **remappable, conflict-checked** shortcut table verified against Cairn's exact hospital browser/OS/AT matrix.
  4. **Make `Copy accession ID` safe:** Provide a visible **Copy ID** button right next to the accession ID with accessible name including the ID (e.g., `Copy accession ID ACC-10482`), handle `navigator.clipboard.writeText()` rejection explicitly (show an error toast instead of silently failing or falsely announcing success), and announce the exact copied accession ID via `role="status"` so clinicians never paste a stale/wrong-patient ID.
  5. **Make `Refresh annotations` non-destructive:** Merge server updates with conflict detection (never overwrite unsaved local drafts), show a last-synced timestamp + `aria-busy` state, and prefer automatic background sync (SSE/WebSocket/polling) so manual refresh is rarely needed.

---

### 6. Cross-Cutting Clinical Safety & UX Gaps (Medium–High)
- **Multi-patient tab scoping (wrong-patient risk):** With in-portal patient tabs, every shortcut must resolve against the **currently active, visible tab's study ID**, not stale global store state. Persist open tab identifiers in URL/session state so an intentional browser refresh doesn't drop open cases.
- **Role, lifecycle, and state guards (`canRun`):** Disable deletion on signed/locked annotations, restrict urgent flagging and annotation edits by clinician RBAC role, and block mutations while requests are pending or offline unless queued transparently.
- **Visible UI parity & discoverability:** Every shortcut must remain an accelerator for a **visible, keyboard-reachable button/menu control** (never the sole way to act). Add a visible **Keyboard shortcuts** button in the toolbar/help menu listing active bindings and whether single-key mode is on or off.
- **State & status feedback (WCAG 4.1.2 / 4.1.3):** Use `aria-pressed` on bookmark/flag toggles and polite `aria-live` (`role="status"`) announcements naming the action **and** target study/accession ID.

---

## Recommended Replacement Matrix

| Action | Visible Primary Control | Default Shortcut | Safety & Feedback |
| :--- | :--- | :--- | :--- |
| **Delete draft annotation** | Delete button on selected annotation | `Delete` / `Backspace` *(viewer/item focus only)* | Draft + RBAC check; soft delete + Undo toast + scoped `Mod+Z`; confirm modal for permanent purge; audit log |
| **Bookmark study** | Toggle button (`aria-pressed`) | **Off by default** *(user-remappable; viewer-scoped opt-in)* | Reversible toggle; polite live announcement naming study ID |
| **Flag scan for urgent review** | High-contrast **Flag urgent** button | **None bare** *(user-remappable chord opens dialog)* | Opens urgency/reason confirm step (no silent one-key page); `aria-pressed` / badge; audit log |
| **New patient tab** | **`+ New patient`** button in tab bar | **Off / remappable** *(or Command Palette after browser-policy test)* | Never `Cmd+T`/`Ctrl+T`; preserve active tab IDs in URL/session |
| **Refresh annotations** | **Refresh** button + last-synced timestamp | **Off / remappable** *(plus auto-sync)* | Never `Ctrl+R`; non-destructive merge + conflict banner + `aria-busy` + live status |
| **New addendum note** | **`+ New addendum`** button in notes header | **Off / remappable** | Never `Ctrl+N`/`Cmd+N`; opens inside active patient context |
| **Copy accession ID** | **Copy ID** button beside accession ID | **Off / remappable** *(never `Ctrl+Alt+C`)* | Clipboard API error handling; announces exact copied accession ID |

---

## Pre-Release Verification Gate

Require these checks in staging before approving release:
1. **Typing & IME:** Type `xray`, `bilateral`, `fracture`, `café`, and active Japanese/Chinese/Korean IME compositions into every `<input>`, `<textarea>`, `contenteditable` editor, search box, combobox, and Shadow DOM input with a draft annotation selected — confirm **zero** shortcut triggers.
2. **Modals, repeat, modifiers:** Open every modal/alert dialog, press `x`/`b`/`f`/`Delete`, hold keys down (`event.repeat`), and press `Ctrl+X`, `Ctrl+B`, `Ctrl+F`, `Ctrl+N` (macOS text editing) — confirm **zero** background mutations.
3. **Undo & draft guards:** Delete a draft annotation, verify Undo restores it intact (keyboard + pointer + screen reader), verify signed annotations cannot be deleted, and verify unauthorized roles cannot delete/flag.
4. **Screen readers:** Test in **JAWS + Chrome/Edge (Windows)**, **NVDA + Firefox/Chrome (Windows)**, and **VoiceOver + Safari (macOS)** — confirm `<main>` landmark exists, browse-mode keys (`H`, `T`, `B`, `F`, `X`, arrows, table nav) work across charts/notes, `aria-pressed` and `role="status"` announce cleanly, and canvas focus never traps `Tab`.
5. **Dictation / WCAG 2.1.4:** Verify bare shortcuts are `OFF` by default, profile-persisted toggle/remap works with conflict checking, and simulated dictation strings do not trigger actions.
6. **Cross-platform & international:** Test **Windows (Edge/Chrome)**, **macOS (Safari/Chrome)**, **VDI/Citrix** if used, and a non-US **AltGr** layout (e.g., US-International / Polish `AltGr+C`) — confirm `Cmd+T`, `Ctrl+R`, `Ctrl+N` retain native browser behavior and clipboard copy handles success and permission-denied errors visibly.
7. **Multi-tab & audit:** With 2+ patient tabs open, confirm actions only affect the active tab, refresh merges without losing drafts, and deletion/urgent-flag/restore audit entries record the right patient/study ID.
