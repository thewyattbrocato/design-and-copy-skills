**Release decision: Block release.** Feature-flag global shortcuts **off** (or revert the change) before shipping. As written, normal charting—typing words containing `x`, `b`, or `f`, using `Ctrl+X`/`Ctrl+F`/`Ctrl+B`, dictating notes, or reading the chart with a screen reader—can permanently destroy draft clinical annotations, mis-route urgent triage, and lock assistive-technology users out of patient records.

---

## Audit Ranked by Harm

| Rank | Severity | Issue | Primary Harm |
|---:|---|---|---|
| **1** | **P0 — Critical** | **`x` permanently deletes the selected draft annotation with no undo or confirmation** | Irreversible loss of clinical findings/measurements before sign-off. |
| **2** | **P0 — Critical** | **Unguarded `window` `keydown` handlers** (no `target`, modifier, `defaultPrevented`, modal, repeat, or IME checks) | Force multiplier: guarantees accidental triggers during typing, rich-text editing, modal workflows, dictation, and IME input. |
| **3** | **P0 — Critical** | **`role="application"` on `<main>`** | Disables screen-reader browse mode across the entire chart, clinical notes, and tables—making patient data unreadable/unnavigable for AT users. |
| **4** | **P0 — Critical** | **`f` flags the scan for urgent review on a bare key** | False positives trigger alert fatigue and wasted STAT capacity; if implemented as a silent toggle, false negatives can hide genuinely urgent scans. |
| **5** | **P1 — High** | **Bare single-letter shortcuts enabled by default with no off switch or remap** | Fails WCAG 2.1/2.2 **2.1.4 Character Key Shortcuts (Level A)** across all three allowed mechanisms; breaks voice dictation (common in radiology) and harms motor-impaired users. |
| **6** | **P1 — High** | **Colliding, browser-reserved, and mixed-OS chords (`Ctrl+Alt+C`, `Ctrl+R`, `Ctrl+N`, `Cmd+T`)** | International `AltGr` and macOS VoiceOver collisions, silent clipboard overwrite/wrong-patient paste risk, broken reload/unsaved-work loss, broken browser shortcuts, and Mac/Windows drift. |
| **7** | **P2 — Medium** | **`b` bookmarks the study on a bare key** | Pollutes clinician saved lists/worklists; collides with `Ctrl+B` bold, dictation, and screen-reader button navigation. |

---

## Findings & Concrete Fixes

### 1. Permanent, Unrecoverable Deletion on `x` (P0)
- **Harm:** Single-key hard delete violates clinical data-safety expectations and **WCAG 3.3.4 Error Prevention (Legal, Financial, Data — Level AA)** (user-controllable data deletion must be reversible, checked, or confirmed). Combined with Finding #2, typing *"thorax"*, *"proximal"*, *"pneumothorax"*, or *"exam"*, or pressing `Ctrl+X` to cut text while a draft annotation is selected, permanently destroys clinical work.
- **Fix:**
  - Replace hard delete with **soft delete** (recoverable "Deleted drafts" state until sign-off) with an audit-log entry (user, timestamp, accession ID, annotation ID).
  - Show a persistent **Undo toast** (10–15 seconds, `role="status"` / `aria-live="polite"`) and wire Undo to `Cmd/Ctrl+Z`.
  - Remove bare `x`. Bind deletion **only** to `Delete` / `Backspace` when an annotation item or canvas shape has explicit focus. Reserve a modal confirmation dialog (default focus on **Cancel**) strictly for irreversible purge actions (e.g., emptying deleted drafts).

### 2. Unguarded Global `window` `keydown` Listeners (P0)
- **Harm:** Without guards, handlers fire while:
  - Typing in `<input>`, `<textarea>`, `<select>`, `contenteditable` notes, Shadow DOM controls, or ARIA text/composite widgets (`textbox`, `searchbox`, `combobox`, `listbox`, etc.).
  - Pressing standard editing chords (`Ctrl+X` cut → deletes annotation; `Ctrl+F` find → flags urgent; `Ctrl+B` bold → bookmarks study) if modifiers aren't strictly checked.
  - Holding a key (`event.repeat === true`), repeating destructive or toggle actions.
  - Operating inside a confirmation modal, sign-off sheet, or patient-switch dialog (mutating the underlying chart out of view).
  - Composing text via IME (CJK, accented characters, dead keys).
  - Child widgets already handled the event (`event.defaultPrevented === true`).
- **Fix:** Route **every** shortcut through one fail-closed dispatcher/guard:

```ts
type ResolvedBinding = {
  id: string;
  key: string; // normalized lowercase event.key, e.g. 'k' or 'Delete'
  ctrl: boolean;
  meta: boolean;
  alt: boolean;
  shift: boolean;
  repeatable?: boolean;
  allowInInputs?: boolean;
  scopeElement?: HTMLElement | null; // required for focus-scoped actions
  isSingleChar: boolean; // true for bare letter/number/symbol/punctuation keys
};

type ShortcutContext = {
  hasBlockingOverlay: () => boolean; // app modal stack + DOM fallback
  singleKeyShortcutsEnabled: boolean; // loaded from clinician account profile (default: false)
  disabledIds: Set<string>;
};

const EDITABLE_OR_COMPOSITE_SELECTOR = [
  'input',
  'textarea',
  'select',
  '[contenteditable=""]',
  '[contenteditable="true"]',
  '[contenteditable="plaintext-only"]',
  '[role="textbox"]',
  '[role="searchbox"]',
  '[role="combobox"]',
  '[role="spinbutton"]',
  '[role="listbox"]',
  '[role="menu"]',
  '[role="tree"]',
  '[role="slider"]',
].join(',');

function getEventTarget(event: KeyboardEvent): EventTarget | null {
  return event.composedPath?.()[0] ?? event.target;
}

function isEditableOrComposite(target: EventTarget | null): boolean {
  if (!(target instanceof Element)) return false;
  if (target instanceof HTMLElement && target.isContentEditable) return true;
  return Boolean(target.closest(EDITABLE_OR_COMPOSITE_SELECTOR));
}

function hasDomBlockingOverlay(): boolean {
  return Boolean(document.querySelector('[aria-modal="true"], dialog:modal'));
}

export function shouldHandleShortcut(
  event: KeyboardEvent,
  binding: ResolvedBinding,
  ctx: ShortcutContext
): boolean {
  if (event.defaultPrevented) return false;
  // keyCode === 229 catches legacy Safari/WebKit ordering around compositionend
  if (event.isComposing || event.keyCode === 229) return false;
  if (event.getModifierState?.('AltGraph')) return false;
  if (ctx.disabledIds.has(binding.id)) return false;
  if (!binding.repeatable && event.repeat) return false;
  if (ctx.hasBlockingOverlay() || hasDomBlockingOverlay()) return false;

  if (binding.isSingleChar && !binding.scopeElement && !ctx.singleKeyShortcutsEnabled) {
    return false;
  }

  const target = getEventTarget(event);
  if (!binding.allowInInputs && isEditableOrComposite(target)) return false;
  if (binding.scopeElement && !(target instanceof Node && binding.scopeElement.contains(target))) {
    return false;
  }

  return (
    event.ctrlKey === binding.ctrl &&
    event.metaKey === binding.meta &&
    event.altKey === binding.alt &&
    event.shiftKey === binding.shift &&
    event.key.toLowerCase() === binding.key.toLowerCase()
  );
}
```

*(Note: reject any binding at registration time that uses `ctrl && alt`, browser-reserved chords, duplicate combos, or bare single-character keys without explicit opt-in/scope.)*

### 3. `role="application"` on `<main>` (P0)
- **Harm:** Why JAWS intercepted `b` and `f`: in browse/virtual-cursor mode (JAWS and NVDA), `b` jumps to the next **button**, `f` to the next **form field**, and `x` to the next **checkbox**. Putting `role="application"` on `<main>` forces screen readers out of browse mode across the entire chart, breaking headings (`h`), tables (`t` + cell navigation for labs/vitals/meds), lists (`l`), links (`k`), and normal arrow-key reading of clinical notes. Unless every reading command is re-implemented manually inside `<main>`, clinical text becomes unreachable or unreadable.
- **Fix:**
  - **Remove `role="application"` from `<main>` immediately.** Keep `<main aria-label="Patient chart">` as normal document markup with proper headings, tables (`<th scope>`), lists, and labelled controls.
  - Scope any viewer-specific key handling (e.g., slice scrubbing, pan/zoom) strictly to the interactive imaging viewport container (`role="region"` with `aria-label="Imaging viewer"`, `tabindex="0"`, and `aria-describedby` instructions). Do **not** wrap clinical notes, patient headers, or chart tables in an interactive application role. (Per WAI-ARIA APG, `role="application"` is a rare last resort only for tightly bounded, custom-engineered widgets.)

### 4. Urgent-Review Flagging on Bare `f` (P0)
- **Harm:** `f` carries much higher clinical stakes than bookmarking:
  - **False positive:** Accidental trigger via note text (*"fracture"*, *"fluid"*, *"findings"*), `Ctrl+F` (without modifier checks), or radiology speech dictation (e.g., Dragon Medical One / PowerScribe / Voice Control) floods STAT queues and erodes clinician trust in urgent alerts.
  - **False negative:** If `f` is a silent toggle, an accidental second tap (or stray key) can **clear** an existing urgent flag without notice, risking delayed critical care.
- **Fix:**
  - Remove bare `f`.
  - Make **Flag for urgent review** a clearly labelled button (plus Command Palette action) that opens a lightweight triage popover (priority/destination + optional reason + explicit **Flag urgent** confirm button).
  - Never allow a silent toggle to unflag an urgent study; require an explicit **Clear urgent flag** action with reason. Write immutable audit-log entries for both flagging and clearing, and announce status changes via `aria-live="polite"`.

### 5. Bare Single-Letter Shortcuts On by Default with No Opt-Out or Remap (P1)
- **Harm:** Directly fails **WCAG 2.1/2.2 SC 2.1.4 Character Key Shortcuts (Level A)**—none of the three required options (turn off, remap to include a non-printable modifier, or restrict to focus) is satisfied. Creates constant accidental triggers for radiologists using voice dictation, clinicians with tremors/dexterity needs, and non-QWERTY layouts.
- **Fix:**
  - Ship bare single-letter global shortcuts **disabled by default**.
  - Add a **Keyboard Shortcuts** settings panel stored on the **clinician's authenticated account profile** (not `localStorage`, since hospitals use shared workstations/WOWs) with:
    - Master toggle for single-character shortcuts (default: `false`).
    - Per-action remapping with validation (rejecting browser-reserved chords, `Ctrl+Alt`, and conflicts) plus a "Reset to defaults" button.
    - Explicit note warning clinicians about dictation/screen-reader collisions before enabling any single-key shortcut.
  - Provide a visible toolbar button for the shortcut help dialog (don't bind bare `?` globally without the same 2.1.4 opt-out/remap rules).

### 6. Colliding, Browser-Reserved, and Mixed-OS Chords (P1)
Sub-ranked from highest harm to lowest harm:

1. **`Ctrl+Alt+C` (Copy accession ID) — Highest harm of the four**
   - On Windows, **`AltGr` is reported as `Ctrl+Alt`**, so clinicians on international layouts (e.g., Polish, Spanish, Turkish, Czech, Croatian) trigger this accidentally while typing.
   - On macOS, **`Ctrl+Option` (`Ctrl+Alt`) is the default VoiceOver modifier (`VO`)**, colliding directly with screen-reader commands.
   - Frequently intercepted or mangled by VDI/Citrix/RDP clients common in hospitals.
   - Silent clipboard overwrite destroys whatever clinical text the clinician had copied and creates a **wrong-patient paste risk** (pasting an unintended accession ID into the wrong chart/ticket) and unnecessary PHI sitting in OS clipboard history on shared workstations.
2. **`Ctrl+R` (Refresh annotations)**
   - Unlike `Ctrl+T`/`Ctrl+N`, browsers generally *allow* `preventDefault()` on `Ctrl+R`, silently breaking standard reload recovery on Windows/Linux when the portal stalls.
   - Risk of **silently overwriting unsaved draft annotations** if re-fetch replaces local dirty state.
   - Diverges from macOS (`Cmd+R`).
3. **`Ctrl+N` (New addendum note)**
   - **Browser-reserved** on Windows/Linux (Chrome, Edge, Firefox) — standard web pages cannot override it; it spawns a new browser window instead.
   - On **macOS**, `Ctrl+N` is a standard Cocoa text-editing shortcut (**move cursor down one line**); intercepting it breaks editing inside clinical notes.
4. **`Cmd+T` (New patient tab inside portal)**
   - **Browser-reserved** on macOS — `preventDefault()` is ignored in standard tabs (don't use the Keyboard Lock API to hijack browser tabs in a clinical portal).
   - **macOS-only** binding leaves Windows/Linux clinicians (most hospital desktops) with no equivalent.

**Fix:** Eliminate all four bindings and avoid `Ctrl+Alt+*` (Windows `AltGr` / macOS `VO`), `Alt+Shift+*` (Chrome/Edge toolbar focus / Firefox accesskeys), and `Cmd/Ctrl+Shift+T/N/R/B/C` (reopen tab / private window / hard reload / bookmarks bar / DevTools). In web apps, safe global single chords are scarce—use **visible UI buttons + a `Cmd/Ctrl+K` Command Palette** as the primary keyboard-first workflow.

### 7. Bookmark Study on Bare `b` (P2)
- **Harm:** Pollutes clinician saved-study lists/worklists whenever typing *"bilateral"*, *"biopsy"*, *"bleed"*, or *"blood"*, collides with `Ctrl+B` bold in rich-text editors, disrupts voice dictation, and breaks JAWS/NVDA "next button" navigation.
- **Fix:** Remove bare `b`; use a visible toggle button (`aria-pressed`) + Command Palette action + Undo toast (`aria-live="polite"`), or allow user-configured/focus-scoped binding via settings.

---

## Recommended Replacement Model

| Action | Remove | Ship Instead |
|---|---|---|
| **Global action launcher** | — | Visible header button + **`Cmd/Ctrl+K`** Command Palette (works cleanly in standard browsers; keeps UI button fallback) |
| **Delete selected draft annotation** | Bare `x` (hard delete) | **Focus-scoped `Delete` / `Backspace`** inside annotation panel/canvas → **soft delete** + 10–15s Undo toast (`Cmd/Ctrl+Z`) + Deleted drafts view |
| **Flag scan for urgent review** | Bare `f` | Visible button + Command Palette → lightweight triage popover (reason/priority + explicit **Flag urgent** confirm + immutable audit log; separate **Clear flag** action) |
| **Bookmark study** | Bare `b` | Visible toggle (`aria-pressed`) + Command Palette + Undo toast |
| **New patient tab (in-portal)** | `Cmd+T` | Visible **`+ Patient tab`** button + Command Palette (+ optional user-remapped chord) |
| **Refresh annotations** | `Ctrl+R` | Visible **Refresh** button in annotations panel + Command Palette; **guard/merge dirty unsaved drafts** before overwriting |
| **New addendum note** | `Ctrl+N` | Visible **`+ Addendum`** button + Command Palette (+ optional user-remapped chord) |
| **Copy accession ID** | `Ctrl+Alt+C` | Visible copy icon button beside the accession ID + Command Palette → explicit toast confirmation (e.g., `"Copied accession ID …"`); review PHI clipboard policy for shared workstations |

---

## Pre-Release Verification Checklist

- [ ] **Screen readers:** Test **JAWS (Chrome/Edge)**, **NVDA (Firefox/Chrome)**, and **VoiceOver (Safari)** with `<main>` restored. Confirm `b`, `f`, `x`, `h`, `t`, and table cell navigation read patient notes, labs, and vitals normally.
- [ ] **Voice dictation:** Dictate phrases containing *"thorax"*, *"proximal"*, *"fluid"*, *"fracture"*, *"bilateral"*, *"biopsy"*, and standalone letters in **Dragon Medical / macOS Voice Control / Windows Voice Access** with zero unintended actions.
- [ ] **Input & editing guards:** Test `<input>`, `<textarea>`, `contenteditable` notes, Shadow DOM inputs, `combobox`/`listbox` widgets, `Ctrl+X`/`Ctrl+F`/`Ctrl+B`, macOS `Ctrl+N` (line down), and held-key repeat (`event.repeat`).
- [ ] **Modals & overlays:** Verify background shortcuts cannot fire while any modal, sign-off dialog, or patient-switch alert is open.
- [ ] **IME & international layouts:** Verify CJK composition (including Safari around `compositionend`) and Windows `AltGr+C` (Polish/Spanish/German layout) + macOS `Option+C` do not trigger shortcuts.
- [ ] **Browser & recovery behavior:** Confirm `Cmd/Ctrl+T`, `Ctrl+N`, and `Cmd/Ctrl+R` retain native browser behavior, and reloading with unsaved clinical notes triggers a `beforeunload` warning.
- [ ] **Preferences & workstation hygiene:** Confirm single-key shortcuts default to **OFF**, follow the authenticated clinician profile across shared workstations/WOWs, and pass remap/conflict checks (WCAG 2.1.4) and Undo/soft-delete recovery (WCAG 3.3.4).
- [ ] **Clinical audit trail:** Confirm delete/restore and urgent flag/unflag emit immutable audit records with clinician identity and timestamp.
