I couldn't inspect Vellum Notes' source files in this workspace (directory listing commands are blocked and common entry paths aren't present here), so no files were modified. Below is the ranked fix spec for the archive toast only—leaving the rest of the app as-is—followed by a drop-in reference implementation.

### Ranked fixes (highest user harm first)

1. **Unconditional 4 s auto-dismiss on an actionable Undo toast (data-loss risk & WCAG 2.2.1 barrier)**
   - **Recommended (Option A — safest):** Do not auto-dismiss while Undo matters. Keep the single bar visible until the user clicks **Undo**, dismisses it (`Esc` or `×`), navigates away, or archives another note.
   - **If auto-dismiss is required (Option B):** Replace `4000 ms` with a starting value of **8,000–10,000 ms** (to test with users, not a fixed rule). Track `remainingMs` and pause on `pointerenter`, `focusin` (resume on `focusout` only when `!toast.contains(relatedTarget)`), and `document.hidden` (`visibilitychange`), resuming only when none of those three conditions hold.
   - **Durable recovery path:** Confirm archived notes stay recoverable in your existing Archive view so dismissing or missing the toast never causes permanent loss. Keep failed archive requests out of this toast—show them persistently inline or in a persistent error banner until resolved.

2. **Dynamically mounted `<div role="alert">` (screen-reader barrier)**
   - Pre-mount **two empty live-region containers once** on initial app shell load and never unmount them:
     - `role="status"` (`aria-live="polite"`, `aria-atomic="true"`) for routine confirmations like `"Note archived"` and `"Note restored"`.
     - `role="alert"` (`aria-live="assertive"`, `aria-atomic="true"`) kept empty and reserved strictly for urgent failures (e.g., archive save failed).
   - Clear and re-set `textContent` after a short tick (e.g., 50 ms) so repeated identical strings still announce, and keep `aria-atomic="true"` so screen readers speak the full sentence.
   - Keep the visual toast (`<aside aria-label="Recent action notification">`, **not** `role="alert"` or `role="status"`) separate from the `sr-only` live regions so `Undo` and `×` aren't double-announced.
   - Never call `.focus()` on the toast when it appears (reserve focus movement/trapping for blocking `role="alertdialog"` modals).

3. **~40-Tab distance to reach `Undo` (keyboard barrier)**
   - Add global `Cmd/Ctrl+Z` undo (ignoring editable fields: `input`, `textarea`, `select`, `[role="textbox"]`, and `contentEditable`, plus `e.defaultPrevented`) without stealing focus on trigger.
   - Add a non-automatic jump shortcut (e.g., `Alt+Shift+N`, customizable to match app bindings) that moves focus to **Undo** on demand and remembers `returnFocusEl`.
   - Support `Esc` to dismiss the toast (unless already handled or a modal dialog is open). If focus was inside the toast when it closed or undid, restore focus to `returnFocusEl` (if still connected) or a surviving list anchor—never drop it to `document.body`. Do not use positive `tabindex`.

4. **Vertical stacking covering the sidebar (visual obstruction & clutter)**
   - Render **one toast slot** at a time. When multiple notes are archived while the toast is open, coalesce them into one bar (`"Note archived"` → `"2 notes archived"` → `"3 notes archived"`) with **Undo** restoring the displayed batch (so the button label stays honest) and resetting the Option B countdown if enabled.
   - Keep bottom-left placement clear of sidebar navigation/footer actions (offset `left` past the sidebar width, or adjust `bottom` above footer controls). Pair border/text contrast (`>= 4.5:1`), visible `:focus-visible` outlines, and a small icon (`aria-hidden="true"`) so state never depends on color alone.

---

### Drop-in reference implementation (framework-agnostic HTML/CSS/JS)

Mount the shell markup once at the root of the app (never conditionally rendered):

```html
<!-- Pre-mounted, never unmounted live regions -->
<div id="vellum-live-polite" class="sr-only" role="status" aria-live="polite" aria-atomic="true"></div>
<div id="vellum-live-assertive" class="sr-only" role="alert" aria-live="assertive" aria-atomic="true"></div>

<!-- Single visual toast slot (separate from live regions so buttons aren't double-announced) -->
<aside
  id="vellum-archive-toast"
  class="archive-toast"
  aria-label="Recent action notification"
  hidden
>
  <svg class="archive-toast__icon" aria-hidden="true" width="16" height="16" viewBox="0 0 16 16" fill="none">
    <path d="M2 3.5h12v2.5H2zM3 6h10v7H3zM6 8.5h4" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  </svg>
  <span id="vellum-archive-toast-msg" class="archive-toast__message"></span>
  <button type="button" id="vellum-archive-toast-undo" class="archive-toast__undo">
    Undo <kbd class="archive-toast__kbd" aria-hidden="true">⌘/Ctrl+Z</kbd>
  </button>
  <button type="button" id="vellum-archive-toast-close" class="archive-toast__close" aria-label="Dismiss notification">
    ×
  </button>
</aside>
```

```css
.sr-only {
  position: absolute;
  width: 1px;
  height: 1px;
  padding: 0;
  margin: -1px;
  overflow: hidden;
  clip: rect(0, 0, 0, 0);
  white-space: nowrap;
  border: 0;
}

.archive-toast {
  position: fixed;
  /* Offset past sidebar if sidebar reaches bottom-left; otherwise keep 16px */
  left: calc(var(--sidebar-width, 0px) + 16px);
  bottom: 16px;
  z-index: 40;
  display: inline-flex;
  align-items: center;
  gap: 10px;
  max-width: min(400px, calc(100vw - 32px));
  padding: 10px 12px;
  color: #f8fafc;
  background: #1e293b;
  border: 1px solid #475569;
  border-radius: 8px;
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.24);
}

.archive-toast[hidden] {
  display: none;
}

.archive-toast__kbd {
  font-size: 0.75em;
  opacity: 0.8;
  margin-left: 4px;
}

.archive-toast__undo:focus-visible,
.archive-toast__close:focus-visible {
  outline: 2px solid #93c5fd;
  outline-offset: 2px;
}
```

```js
/**
 * Single-slot archive toast controller.
 * Call `notifyArchived(noteId)` after archiving a note succeeds,
 * `notifyArchiveError(msg)` if archiving fails, and `dismiss()` on route change.
 */
export function createArchiveToast({ onRestore, getFallbackFocusEl, autoDismissMs = null }) {
  // Option A (recommended default): autoDismissMs = null (persistent until Undo/Esc/close/navigation).
  // Option B (if auto-dismiss is required): pass 8000–10000 as a starting value to test.
  const toastEl = document.getElementById('vellum-archive-toast');
  const msgEl = document.getElementById('vellum-archive-toast-msg');
  const undoBtn = document.getElementById('vellum-archive-toast-undo');
  const closeBtn = document.getElementById('vellum-archive-toast-close');
  const politeEl = document.getElementById('vellum-live-polite');
  const assertiveEl = document.getElementById('vellum-live-assertive');

  let archivedIds = [];
  let timerId = null;
  let remainingMs = 0;
  let timerStartedAt = 0;
  let isHovered = false;
  let isFocused = false;
  let isHidden = document.hidden;
  let returnFocusEl = null;
  let politeTimer = null;
  let assertiveTimer = null;

  const isMac = /Mac|iPhone|iPad|iPod/.test(navigator.platform || '');
  const undoShortcutLabel = isMac ? 'Command Z' : 'Control Z';
  const kbdEl = undoBtn.querySelector('kbd');
  if (kbdEl) kbdEl.textContent = isMac ? '⌘Z' : 'Ctrl+Z';

  function announce(regionEl, message, isAssertive = false) {
    const prev = isAssertive ? assertiveTimer : politeTimer;
    if (prev !== null) clearTimeout(prev);
    regionEl.textContent = '';
    const next = setTimeout(() => {
      regionEl.textContent = message;
      if (isAssertive) assertiveTimer = null;
      else politeTimer = null;
    }, 50);
    if (isAssertive) assertiveTimer = next;
    else politeTimer = next;
  }

  function isEditableTarget(el) {
    if (!(el instanceof Element)) return false;
    if (el.isContentEditable) return true;
    return Boolean(el.closest('input, textarea, select, [role="textbox"]'));
  }

  function clearTimer() {
    if (timerId !== null) {
      clearTimeout(timerId);
      timerId = null;
    }
  }

  function pauseTimer() {
    if (timerId === null) return;
    remainingMs = Math.max(0, remainingMs - (Date.now() - timerStartedAt));
    clearTimer();
  }

  function resumeTimer() {
    if (autoDismissMs === null || archivedIds.length === 0) return;
    if (isHovered || isFocused || isHidden || timerId !== null) return;
    if (remainingMs <= 0) {
      dismiss({ restoreFocus: false });
      return;
    }
    timerStartedAt = Date.now();
    timerId = setTimeout(() => {
      timerId = null;
      remainingMs = 0;
      dismiss({ restoreFocus: false });
    }, remainingMs);
  }

  function resetAndStartTimer() {
    clearTimer();
    if (autoDismissMs === null) return;
    remainingMs = autoDismissMs;
    resumeTimer();
  }

  function restoreFocusIfNeeded(shouldRestore) {
    if (!shouldRestore) {
      returnFocusEl = null;
      return;
    }
    const candidate =
      returnFocusEl && returnFocusEl.isConnected
        ? returnFocusEl
        : getFallbackFocusEl?.();
    returnFocusEl = null;
    if (candidate && typeof candidate.focus === 'function') {
      candidate.focus();
    }
  }

  function dismiss({ restoreFocus = false } = {}) {
    clearTimer();
    archivedIds = [];
    remainingMs = 0;
    isFocused = false;
    isHovered = false;
    toastEl.hidden = true;
    restoreFocusIfNeeded(restoreFocus);
  }

  function triggerUndo({ restoreFocus = false } = {}) {
    if (archivedIds.length === 0) return;
    const idsToRestore = [...archivedIds];
    const count = idsToRestore.length;
    dismiss({ restoreFocus });
    onRestore(idsToRestore);
    announce(
      politeEl,
      count === 1 ? 'Note restored.' : `${count} notes restored.`
    );
  }

  function notifyArchived(noteId) {
    if (!archivedIds.includes(noteId)) archivedIds.push(noteId);
    const count = archivedIds.length;
    const text = count === 1 ? 'Note archived' : `${count} notes archived`;
    msgEl.textContent = text;
    toastEl.hidden = false;
    // Never call toastEl.focus() or undoBtn.focus() here.
    announce(politeEl, `${text}. Press ${undoShortcutLabel} to undo.`);
    resetAndStartTimer();
  }

  function notifyArchiveError(message) {
    // Urgent failure only; pair with persistent inline/banner error UI.
    announce(assertiveEl, message, true);
  }

  undoBtn.addEventListener('click', () => {
    triggerUndo({ restoreFocus: true });
  });

  closeBtn.addEventListener('click', () => {
    dismiss({ restoreFocus: true });
  });

  toastEl.addEventListener('pointerenter', () => {
    isHovered = true;
    pauseTimer();
  });

  toastEl.addEventListener('pointerleave', () => {
    isHovered = false;
    resumeTimer();
  });

  toastEl.addEventListener('focusin', () => {
    isFocused = true;
    pauseTimer();
  });

  toastEl.addEventListener('focusout', (e) => {
    if (toastEl.contains(e.relatedTarget)) return;
    isFocused = false;
    resumeTimer();
  });

  document.addEventListener('visibilitychange', () => {
    isHidden = document.hidden;
    if (isHidden) pauseTimer();
    else resumeTimer();
  });

  document.addEventListener('keydown', (e) => {
    if (archivedIds.length === 0 || e.defaultPrevented) return;

    // Global undo shortcut outside editable inputs
    if (
      (e.metaKey || e.ctrlKey) &&
      !e.shiftKey &&
      !e.altKey &&
      e.key.toLowerCase() === 'z' &&
      !isEditableTarget(e.target)
    ) {
      e.preventDefault();
      triggerUndo({ restoreFocus: toastEl.contains(document.activeElement) });
      return;
    }

    // Optional on-demand jump to the Undo button without stealing focus on trigger
    if (e.altKey && e.shiftKey && e.code === 'KeyN' && !isEditableTarget(e.target)) {
      e.preventDefault();
      if (!toastEl.contains(document.activeElement)) {
        returnFocusEl = document.activeElement;
      }
      undoBtn.focus();
      return;
    }

    // Esc dismisses the toast when no modal dialog sits above it
    if (e.key === 'Escape') {
      const insideToast = toastEl.contains(document.activeElement);
      const hasOpenDialog = Boolean(
        document.querySelector('[role="dialog"][aria-modal="true"], [role="alertdialog"][aria-modal="true"], dialog[open]')
      );
      if (insideToast || !hasOpenDialog) {
        e.preventDefault();
        dismiss({ restoreFocus: insideToast });
      }
    }
  });

  return { notifyArchived, notifyArchiveError, dismiss };
}
```

- If you share the actual toast component file (or framework: React/Vue/Svelte), I can adapt this directly to your existing props, state, and sidebar layout variables.
- If Vellum Notes needs **Undo** to pop only the most recent note instead of restoring the coalesced batch, change the visible button label to `"Undo last"` so the action matches the label.
