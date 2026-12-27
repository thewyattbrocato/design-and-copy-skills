**Verdict: Hold release.** Do not promote this staging build to production. All six issues are release blockers for a clinical portal; below they are ranked by **clinical harm × likelihood × blast radius × reversibility**, with concrete fixes.

| Rank | Severity | Finding | Primary Harm | Standards / AT Impact |
| --- | --- | --- | --- | --- |
| 1 | **Critical** | Unguarded `window` `keydown` handlers | Normal typing, modals, IME, and `Ctrl+X`/`B`/`F` fire destructive/escalation actions across 100% of users | Event-handling & state-integrity failure |
| 2 | **Critical** | `x` permanently deletes draft annotations | Irreversible loss of clinical findings; incomplete sign-off; collides with JAWS/NVDA `x` (next checkbox) | WCAG 3.3.4 (AA), 2.1.4 (A), 4.1.3 (AA) |
| 3 | **Critical** | `role="application"` on `<main>` | Total screen-reader lockout across patient charts, allergies, labs, and notes; erases `<main>` landmark | WCAG 1.3.1 (A), 2.1.1 (A), 4.1.2 (A); ARIA APG |
| 4 | **High** | Bare `f` (urgent flag) and `b` (bookmark) | False STAT alerts, **silent unflagging** of critical scans (`f`), queue noise (`b`); collides with JAWS/NVDA `f`/`b` | WCAG 2.1.4 (A), 4.1.3 (AA) |
| 5 | **High** | Single-letter shortcuts on by default, no off/remap | Exposes dictation users (Dragon/PowerScribe), tremor/switch users, and shared carts with no escape | WCAG 2.1.4 (A) direct failure |
| 6 | **High** | Reserved/conflicting chords (`Ctrl+R`, `Ctrl+Alt+C`, `Ctrl+N`, `Cmd+T`) | Unsaved-draft loss on reload, broken international typing (`AltGr`), VoiceOver clash, wrong-patient paste risk, silent browser failure | OS / browser / AT / i18n incompatibility |

---

## Ranked Findings & Concrete Fixes

### 1. Critical — Unguarded `window` `keydown` handlers
**Why it is #1:** This is the force multiplier that turns every other shortcut defect into guaranteed live corruption for **every clinician**, not just assistive-tech users.
- **No `event.target` check:** Typing clinical terms containing `x`, `b`, or `f` (`"exam"`, `"biopsy"`, `"fever"`, `"fracture"`, `"x-ray"`) inside notes, addenda, search boxes, or rich-text editors deletes annotations, bookmarks studies, and flags scans urgent. Shadow DOM inputs also hide the real target behind the host element if you only read `event.target`.
- **No `event.defaultPrevented` check:** Keys already consumed by dropdowns, date pickers, autocomplete, or viewer tools execute twice.
- **No open-modal / overlay check:** Pressing keys inside a confirmation dialog, sign-off modal, or allergy alert mutates the patient chart *invisibly behind the modal*.
- **No IME composition check:** CJK, Vietnamese, macOS press-and-hold accents, and dictation bridges that commit via composition fire shortcuts mid-word.
- **Other missing guards that compound this:**
  - **No modifier check on bare letters:** Without requiring no `ctrl`/`meta`/`alt`/`AltGraph`, **`Ctrl+X` (Cut)** triggers `x` (delete), **`Ctrl+B` (Bold)** triggers `b` (bookmark), and **`Ctrl+F` (Find)** triggers `f` (urgent flag).
  - **No `event.repeat` check:** Holding a key fires dozens of repeats—randomly toggling urgent flags back and forth, cascading deletes, or spawning tabs/addenda.
  - **Bubble vs. capture & iframes:** Listeners must run in bubble phase (`capture: false`) so child widgets get first refusal. Embedded viewer/report iframes won't bubble `keydown` to parent `window`, producing inconsistent dead zones.
  - **No target/RBAC/tab verification:** Global actions must confirm a study is loaded, the active tab matches the intended study, and the clinician's role authorizes the mutation.

**Concrete fixes:**
1. Route all shortcuts through one **centralized, declarative shortcut dispatcher** (reference implementation below) registered on the workspace root or `window` in **bubble phase**, cleaned up on unmount.
2. Enforce every guard before matching: `defaultPrevented`, `repeat`, IME (`isComposing`, `keyCode === 229`, tracked `compositionstart`/`end`, `key === 'Dead'`), `AltGraph`, exact modifier match, `composedPath()[0]` editable/ARIA-widget exclusion, `inert`, active modal-stack state, active study/annotation ID, and user RBAC permission.
3. For embedded iframes, expose a narrow, origin-validated command bridge (`postMessage`) rather than hoping `window` catches events.

---

### 2. Critical — `x` permanently deletes selected draft annotation with no undo or confirmation
**Why it harms patients:** One stray keypress (typing, bumping a cart keyboard, dictation slip, or screen-reader navigation) permanently erases a suspected lesion mark, measurement, or callout. If the clinician doesn't notice before signing, an incomplete read enters the medical record.
- **AT collision:** In JAWS and NVDA browse mode, **`x` jumps to the next checkbox** (`Shift+X` previous).
- **Standards:** Fails **WCAG 3.3.4 Error Prevention (AA)** (no reversibility, verification, or confirmation for deleting stored user data), **WCAG 2.1.4 (A)**, and **WCAG 4.1.3 (AA)** (no status announcement; risk of dropping focus to `<body>`).

**Concrete fixes:**
1. **Remove bare `x` globally.** Allow `Delete` / `Backspace` **only when the annotation object itself has keyboard focus inside the viewer**.
2. **Replace hard delete with soft delete + undo:** Move removed drafts to a recoverable state (server-side soft delete/revision history for auditability), show an undo toast (15–30 s) and support `Ctrl+Z` / `Cmd+Z`.
3. **Require confirmation only for irreversible purge:** If permanent deletion exists, expose it as a labeled action opening a dialog that names the exact annotation, defaults focus safely (e.g., `Cancel`), and lets `Escape` dismiss.
4. **Manage focus and announce:** Move focus to the adjacent annotation or viewport summary and announce via `aria-live="polite"` (e.g., `"Measurement draft removed. Undo available."`).

---

### 3. Critical — `role="application"` on `<main>`
**Why it harms patients:** Adding `role="application"` to `<main>` to silence JAWS `b`/`f` keys forces JAWS and NVDA out of browse/virtual-cursor mode across **the entire patient chart, imaging viewer, and clinical notes**.
- Screen-reader clinicians immediately lose `H` / `1`–`6` (section headings like *Allergies*, *Medications*, *Impression*), `T` (lab/vitals tables and cell navigation), `L`/`I` (problem/order lists), `B`/`F`/`E`/`K` (controls/links), and line-by-line arrow reading of clinical notes.
- Overriding `<main>` **destroys the `main` landmark**, preventing users from jumping to primary content.
- Fails **WCAG 1.3.1 (A)**, **2.1.1 (A)**, **4.1.2 (A)**, and **ARIA Authoring Practices Guide** rules (which explicitly prohibit wrapping documents or large regions in `role="application"`), while doing nothing for VoiceOver, dictation, or typing-in-inputs users.

**Concrete fixes:**
1. **Remove `role="application"` from `<main>` immediately** so `<main>` regains native landmark semantics and document browse mode works everywhere.
2. **Fix the root cause** (remove bare `b`/`f`/`x` defaults per Findings #2, #4, and #5).
3. Keep the patient chart, metadata, toolbar buttons, and notes in standard semantic HTML (`<h1>`–`<h3>`, `<section>`, `<table>` with scoped `<th>`, `<ul>`/`<dl>`, `<button>`).
4. If the imaging canvas genuinely needs custom keyboard interaction (slice stepping, pan/zoom), wrap **only the viewport canvas** in `role="region"` (or `role="group"`) with `aria-label="Imaging viewport"`, `tabindex="0"`, `aria-describedby` instructions, and `Escape` to exit any tool mode. Reserve `role="application"` only as a last resort for a tiny, isolated custom widget verified across JAWS, NVDA, and VoiceOver.

---

### 4. High — Bare `f` (flag scan for urgent review) and `b` (bookmark study)
Sub-ranked internally because **`f` carries far higher clinical risk than `b`**:
- **`f` (Urgent Review Flag — High clinical risk):**
  - Accidental triggers generate false STAT alerts, causing alert fatigue and pulling clinicians off genuine emergencies.
  - **Worse failure mode:** If `f` is a blind toggle, a second accidental press (or `event.repeat`) can **silently unflag a genuinely critical scan**.
- **`b` (Bookmark Study — Moderate risk):** Pollutes follow-up/handoff lists and blurs which studies actually require review.
- **AT & voice collision:** In JAWS and NVDA browse mode, **`b` jumps to the next button** and **`f` jumps to the next form field**—two of the most heavily used screen-reader commands. Both also fire under speech dictation.

**Concrete fixes:**
1. **Remove bare `f` and `b` as default global shortcuts.**
2. **Urgent flagging:** Require an explicit "Flag Urgent" button (or Command Palette action) that shows priority/reason and records an audit-log entry with actor + timestamp + study ID. Never allow a bare key or silent toggle to clear an active urgent flag—require an explicit `"Remove urgent flag"` action with confirmation.
3. **Bookmarking:** Provide an explicit toggle button with `aria-pressed="true" | "false"`, visible badge state, and `aria-live="polite"` announcement (e.g., `"Study bookmarked"` / `"Bookmark removed"`).
4. If power users later opt into custom shortcuts for these (Finding #5), keep `Flag Urgent` ineligible for bare single-letter binding.

---

### 5. High — Bare single-letter shortcuts enabled by default with no off or remap setting
**Why it harms clinicians:** Even after fixing `window` `keydown` guards, globally active bare character keys directly fail **WCAG 2.1.4 Character Key Shortcuts (Level A)**—mandatory for healthcare accessibility compliance (ADA, Section 504/508, ACA Section 1557, enterprise procurement). It requires at least one of: turn off, remap to include a non-printable modifier, or restrict to component focus. Right now none exist.
- **Dictation hazard:** Radiologists and nurses heavily rely on Dragon Medical, PowerScribe, and Voice Control; short utterances or command-mode slips routinely inject single characters outside text boxes.
- **Motor/shift hazard:** Tremor, switch/head-pointer users, and bumped Workstation-on-Wheels (WOW) carts in dim reading rooms trigger unintended actions.
- **Shared-workstation risk:** Storing preferences only in `localStorage` breaks when clinicians rotate between carts/rooms.

**Concrete fixes:**
1. **Default all single-character shortcuts to OFF** (opt-in). Note: multi-key letter sequences like `g b` still count as character-key shortcuts under WCAG 2.1.4 and must follow the same rules.
2. **Build a per-user Keyboard Shortcuts settings panel**, persisted **server-side to the authenticated clinician's profile** (syncs across hospital workstations, applies immediately without reload):
   - Master enable/disable switch for custom shortcuts and a separate toggle for character-key shortcuts.
   - Remapping UI backed by a reserved-key blocklist and collision detector.
   - Disallow bare single-letter binding for destructive (`Delete`) and escalation (`Flag Urgent`) actions even when remapping.
   - One-click `"Reset to defaults"`.
3. **Keep `aria-keyshortcuts` synchronized** with each user's live config (omit when disabled so AT never advertises inactive keys).
4. Provide a keyboard-accessible **Shortcuts Help dialog** from the Help/profile menu.

---

### 6. High — OS, browser, AT, and international keyboard collisions
Sub-ranked internally by harm:
1. **`Ctrl+R` (Refresh annotations) — Highest in group:** Unlike tab/window shortcuts, browsers often *do* let `Ctrl+R` be prevented—causing two opposite failures: when caught, clinicians can't hard-reload a stuck page; when missed (focus outside, JS error, or macOS users hitting `Cmd+R`), it **reloads the entire portal and wipes unsaved notes/annotations**.
2. **`Ctrl+Alt+C` (Copy patient accession ID):**
   - **Windows `AltGr` clash:** `Ctrl+Alt` maps to `AltGr` on Windows. Pressing `Ctrl+Alt+C` prevents typing **`ć`** (Polish/Croatian/etc.), **`©`** (US-International), and other layout characters, silently overwriting the clipboard instead.
   - **macOS VoiceOver clash:** `Ctrl+Option` (reported as `ctrlKey + altKey` in DOM events) is the VoiceOver (`VO`) modifier namespace.
   - **Clinical clipboard risk:** Silently overwriting the clipboard without naming the patient/ID risks **wrong-patient ID paste errors** during handoff or EHR entry.
3. **`Ctrl+N` (New addendum note):** Protected browser shortcut (New Window) on Windows/Linux—cannot be reliably overridden in standard tabs. On macOS, **`Ctrl+N` is a native Emacs/Cocoa editor shortcut that moves the cursor down one line**, colliding with note writing.
4. **`Cmd+T` (New patient tab):** Platform-mismatched (`metaKey` only; ignores Windows/Linux) and protected by browsers (New Tab), so it either fails silently in standard tabs or behaves inconsistently inside kiosk/Electron wrappers.

**Concrete fixes:**
1. **Ban** browser/OS-reserved chords (`Cmd/Ctrl+T`, `N`, `W`, `R`, `L`, `Q`, `F`, `Shift+T/N/R/I/J/C`), **`Ctrl+Alt+<key>`** (`AltGr` / VoiceOver `VO`), bare `Alt+<letter>` (Windows menus / macOS Option glyphs), and macOS Cocoa editing keys (`Ctrl+A/E/F/B/N/P/K/D/H`). Also avoid `Alt+Shift` (Windows input-language switch).
2. **Make platform display consistent:** Normalize labels (`⌘` on macOS, `Ctrl` on Windows/Linux) from a single shortcut definition rather than mixing `Cmd` for one action and `Ctrl` for three.
3. **Protect drafts regardless of shortcuts:** Add autosave + `beforeunload` confirmation when unsaved notes/annotations exist so an actual browser reload never loses clinical data.
4. **Harden Copy Accession ID:** Handle Clipboard API rejections with a visible fallback, and announce the exact copied ID + patient identifier via toast and `aria-live="polite"`.

---

## Safer Replacement Map

| Current Shortcut | Action | Recommended Behavior / Binding |
| --- | --- | --- |
| `x` | Delete draft annotation | No global key. Focus-scoped `Delete` / `Backspace` on the focused annotation → **soft delete + Undo** (`Ctrl/Cmd+Z` + toast). Permanent purge requires button + confirmation dialog. |
| `f` | Flag scan for urgent review | No bare key. Explicit `"Flag Urgent"` button (reason/priority + audit log) + Command Palette action. Clearing a flag requires explicit confirmation. |
| `b` | Bookmark study | No bare key. Explicit toggle button (`aria-pressed`) + Command Palette action. Optional opt-in non-reserved shortcut only via user settings. |
| `Cmd+T` | New patient tab | Remove `Cmd+T`. Explicit `"New Patient Tab"` (`+`) button + Command Palette (`Ctrl/Cmd+K`, noting browser search-bar fallback edge cases; also expose a visible header search button). |
| `Ctrl+R` | Refresh annotations | Remove `Ctrl+R`. Explicit `"Refresh"` button + last-synced timestamp + background sync/stale-data banner; autosave + `beforeunload` protects browser reloads. |
| `Ctrl+N` | New addendum note | Remove `Ctrl+N`. Explicit `"New Addendum"` button + Command Palette action. |
| `Ctrl+Alt+C` | Copy accession ID | Remove `Ctrl+Alt+C`. Inline `"Copy accession ID [ID]"` button next to the ID + Command Palette action; toast + `aria-live="polite"` naming the copied ID/patient. |
| `role="application"` on `<main>` | Silence JAWS `b`/`f` | Remove completely. Native `<main>`; keep canvas controls narrowly scoped in `role="region"` with `Escape` exit. |

---

## Reference Guard & Dispatcher (Fix for Finding #1)

Keep a single registry that powers dispatching, the settings UI, conflict validation, the Help dialog, and dynamic `aria-keyshortcuts`:

```ts
const NON_GLOBAL_ROLES = new Set([
  'textbox',
  'searchbox',
  'combobox',
  'spinbutton',
  'listbox',
  'menu',
  'menubar',
  'tree',
  'grid',
  'tablist',
  'slider',
]);

let imeComposing = false;
window.addEventListener('compositionstart', () => { imeComposing = true; });
window.addEventListener('compositionend', () => { imeComposing = false; });

function isBlockedTarget(event: KeyboardEvent): boolean {
  const path = typeof event.composedPath === 'function' ? event.composedPath() : [];
  const raw = path[0] ?? event.target;
  const el = raw instanceof Element ? raw : null;
  if (!el) return false;

  if (el.closest('[inert]')) return true;
  if (el.closest('input, textarea, select')) return true;
  if (el instanceof HTMLElement && el.isContentEditable) return true;
  if (el.closest('[contenteditable]:not([contenteditable="false"])')) return true;

  const roleEl = el.closest('[role]');
  if (roleEl && NON_GLOBAL_ROLES.has(roleEl.getAttribute('role') ?? '')) return true;

  return false;
}

function isModalOpen(): boolean {
  return (
    appOverlayStack.size > 0 ||
    Boolean(document.querySelector('[aria-modal="true"], dialog[open]'))
  );
}

function matchesBinding(event: KeyboardEvent, binding: ShortcutBinding): boolean {
  if (event.getModifierState('AltGraph')) return false;
  if (binding.ctrl && binding.alt) return false; // Block AltGr / macOS VO namespace

  return (
    event.ctrlKey === Boolean(binding.ctrl) &&
    event.metaKey === Boolean(binding.meta) &&
    event.altKey === Boolean(binding.alt) &&
    event.shiftKey === Boolean(binding.shift) &&
    event.key.toLowerCase() === binding.key.toLowerCase()
  );
}

export function onGlobalKeyDown(event: KeyboardEvent): void {
  // Note: keyCode === 229 covers Safari's compositionend-before-keydown quirk.
  if (
    event.defaultPrevented ||
    event.repeat ||
    imeComposing ||
    event.isComposing ||
    event.keyCode === 229 ||
    event.key === 'Dead'
  ) {
    return;
  }

  if (isModalOpen() || isBlockedTarget(event)) return;

  const prefs = getCurrentUserShortcutPrefs(); // server-persisted per clinician
  if (!prefs.enabled) return;

  for (const action of shortcutRegistry) {
    const binding = prefs.bindings[action.id];
    if (!binding) continue;
    if (action.isSingleChar && !prefs.singleKeyEnabled) continue;
    if (!matchesBinding(event, binding)) continue;
    if (!action.canRun(getClinicalContext())) return; // study loaded, tab match, RBAC

    event.preventDefault();
    action.run(getClinicalContext());
    return;
  }
}

// Register in bubble phase (capture: false); remove on unmount.
window.addEventListener('keydown', onGlobalKeyDown);
```

---

## Pre-Release Verification Gate

Before promoting from staging, verify **all** of the following:
- **Screen readers:** JAWS (Chrome/Edge), NVDA (Firefox/Chrome), and VoiceOver (Safari/macOS) can navigate `<main>`, headings, allergy/lab tables, lists, and clinical notes normally; `b`, `f`, and `x` perform browse-mode navigation.
- **Voice dictation & keyboard-only:** Dragon Medical / PowerScribe / Voice Control dictation inside and outside inputs triggers zero unintended deletes, flags, or bookmarks; every action is reachable and operable without shortcuts.
- **Typing & overlays:** Typing `"exam"`, `"biopsy"`, `"fever"`, `"Ctrl+X"`, `"Ctrl+B"`, `"Ctrl+F"` in notes/search/rich-text editors, open modals, Shadow DOM fields, and dropdowns fires zero global shortcuts; key-repeat never toggles or cascades.
- **International & IME:** Windows Polish (`AltGr+C` → `ć`) and US-International (`AltGr+C` → `©`) type cleanly; macOS `Ctrl+N` moves cursor down in notes; CJK and accented dead-key composition never triggers shortcuts.
- **Draft safety & recovery:** Reloading (`Ctrl+R`/`Cmd+R`) with unsaved work warns via `beforeunload` and preserves drafts; deleting an annotation supports undo + `aria-live` announcement + safe focus restoration; clearing an urgent flag requires explicit confirmation.
- **Shared workstations:** Switching clinician accounts loads each user's server-persisted shortcut settings immediately and updates `aria-keyshortcuts` to match.
- **Multi-tab & RBAC:** Switching patient tabs cannot delete/flag/copy data from a background study; unauthorized roles cannot trigger restricted actions; Copy Accession ID handles Clipboard API denial and announces the copied ID.

If you'd like to share the contractor's actual handler file or imaging-viewer markup, I can audit the exact code and provide a minimal patch.
