### Ranked fixes (highest user harm first)

1. **Unconditional 4 s auto-dismiss on an actionable Undo (`setTimeout(..., 4000)`) — data loss & WCAG 2.2.1 barrier**
   - **Fix (Option A — recommended default):** Keep the single archive toast **persistent** until the user clicks `Undo`, dismisses it (`Esc` or close button), navigates away, or triggers a newer batch.
   - **Fix (Option B — if auto-dismiss is required):** Raise the timeout to **8–10 s (starting value to test, not 4 s)** and track `remainingMs` + `startedAt` so the countdown pauses on **pointer hover** (`pointerenter`/`pointerleave`), **keyboard focus inside the toast** (`focusin`/`focusout`), and **hidden tab** (`visibilitychange`).
   - **Both options require a durable recovery route:** Back archiving with an accessible **Archive** view so missing or dismissing the toast never loses a note permanently. (If an archive write fails, do not auto-dismiss it — restore the note state and surface a persistent error.)

2. **Dynamically mounted `<div role="alert">` — dropped screen-reader announcements & wrong urgency**
   - **Fix:** Pre-mount **two empty live-region containers** once in the app shell on initial load using a visually hidden `.sr-only` class (never `display: none`, never conditionally unmounted):
     - Polite (`role="status" aria-live="polite" aria-atomic="true"`) for routine confirmations (`"Note archived…"`, `"3 notes archived…"`, `"Note restored."`).
     - Assertive (`role="alert" aria-live="assertive" aria-atomic="true"`) kept separate and strictly reserved for urgent failures (failed save, lost connection).
   - **Separate announcement from controls:** Keep the visual toast card outside both live regions so screen readers do not double-announce the message alongside button labels. Clear and re-set the polite container text after a short coalescing tick (~50 ms, cancelling any pending tick) so repeated or burst updates announce reliably.

3. **Unreachable `Undo` (~40 Tab stops) & focus-safety risk**
   - **Fix (never call `.focus()` on the toast when it appears):**
     - Handle **`Cmd+Z` / `Ctrl+Z`** globally when an archive batch is active and focus is **not** inside an editable control (`input`, `textarea`, `select`, `contenteditable`).
     - Provide a **user-initiated region-focus shortcut** (below: `F8`, configurable to match any existing shortcut map) that jumps focus to `Undo` only when the user presses it, plus `role="region" aria-label="Notifications"` for landmark navigation. When jumping via shortcut, save `document.activeElement` and restore it on `Undo`/`Esc` (falling back to the restored note or notes-list container if the trigger card was removed).
     - Support **`Esc`** to dismiss when focus is inside the toast, or globally only when no dialog, popover, or editable control owns `Esc`.

4. **3 rapid archives stack 3 toasts over the bottom of the sidebar — occlusion & alert fatigue**
   - **Fix:** Enforce **one toast slot** at a time. Coalesce rapid archives into a single batch array (`pendingIds`), updating the single toast in place from `"Note archived"` → `"2 notes archived"` → `"3 notes archived"`. Have **`Undo` restore the full batch** shown in the message so label and behavior match (resetting the countdown if Option B is enabled, while respecting active pause flags).
   - **Keep chrome clear:** Offset the toast to the bottom-left of the **main workspace** (`left: calc(var(--sidebar-width, 260px) + 16px)`) on desktop, collapsing to `left: 16px` on narrow screens so it never covers the sidebar footer or the **Archive** link.
   - **Non-color cue:** Pair border/surface contrast with a small `aria-hidden="true"` archive icon and plain text — never rely on color alone.

---

### Drop-in reference implementation (keep the rest of the app as-is)

#### 1. App shell HTML (pre-mounted once on initial load)

```html
<!-- Keep mounted permanently on initial load; never conditionally mount/unmount -->
<div id="live-polite" class="sr-only" role="status" aria-live="polite" aria-atomic="true"></div>
<div id="live-assertive" class="sr-only" role="alert" aria-live="assertive" aria-atomic="true"></div>

<!-- Single-slot notification region (outside both live regions) -->
<div
  id="archive-toast-region"
  class="toast-region"
  role="region"
  aria-label="Notifications"
  hidden
>
  <div id="archive-toast" class="toast">
    <svg class="toast__icon" width="16" height="16" viewBox="0 0 16 16" aria-hidden="true">
      <path
        fill="currentColor"
        d="M2 3a1 1 0 0 1 1-1h10a1 1 0 0 1 1 1v2a1 1 0 0 1-1 1H3a1 1 0 0 1-1-1V3Zm1 4h10v6a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V7Zm3.5 2a.75.75 0 0 0 0 1.5h3a.75.75 0 0 0 0-1.5h-3Z"
      />
    </svg>
    <span id="archive-toast-message" class="toast__message"></span>
    <span id="archive-toast-hint" class="toast__hint" aria-hidden="true"></span>
    <button id="archive-toast-undo" type="button" class="toast__action">Undo</button>
    <button id="archive-toast-close" type="button" class="toast__close" aria-label="Dismiss notification">
      <span aria-hidden="true">&times;</span>
    </button>
  </div>
</div>
```

#### 2. CSS (visually hidden live regions + sidebar-safe single slot)

```css
/* Keeps live regions active for assistive tech (do not use display: none) */
.sr-only {
  position: fixed;
  width: 1px;
  height: 1px;
  padding: 0;
  margin: -1px;
  overflow: hidden;
  clip-path: inset(50%);
  white-space: nowrap;
  border: 0;
}

.toast-region {
  position: fixed;
  bottom: 16px;
  left: calc(var(--sidebar-width, 260px) + 16px);
  z-index: 50;
  max-width: min(440px, calc(100vw - var(--sidebar-width, 260px) - 32px));
  pointer-events: none;
}

@media (max-width: 768px) {
  .toast-region {
    left: 16px;
    right: 16px;
    max-width: calc(100vw - 32px);
  }
}

.toast {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 10px 12px;
  border: 1px solid var(--border-strong, #475569);
  border-radius: 8px;
  background: var(--surface-inverse, #1e293b);
  color: var(--text-inverse, #f8fafc);
  pointer-events: auto;
}

.toast__icon {
  flex: 0 0 auto;
}

.toast__message {
  flex: 1 1 auto;
  min-width: 0;
}

.toast__hint {
  font-size: 0.75rem;
  opacity: 0.85;
  white-space: nowrap;
}

.toast__action,
.toast__close {
  flex: 0 0 auto;
  font: inherit;
  cursor: pointer;
  color: inherit;
  background: transparent;
  border: 1px solid currentColor;
  border-radius: 6px;
  padding: 4px 10px;
}

.toast__action:focus-visible,
.toast__close:focus-visible {
  outline: 2px solid currentColor;
  outline-offset: 2px;
}
```

#### 3. JS controller (single-slot batching, Option A/B timing, keyboard & live regions)

```js
/**
 * Wire `onRestoreNotes` to your existing unarchive handler and `getFallbackFocusEl`
 * to your notes list container (e.g., `document.querySelector('#notes-list')`).
 */
export function createArchiveToastController({
  onRestoreNotes,
  getFallbackFocusEl = () => null,
  // Option A (safest default): null = persistent until acted on, dismissed, or superseded.
  // Option B (if auto-dismiss is required): 8000–10000 ms (starting value to test).
  autoDismissMs = null,
}) {
  const livePolite = document.getElementById("live-polite");
  const region = document.getElementById("archive-toast-region");
  const toast = document.getElementById("archive-toast");
  const messageEl = document.getElementById("archive-toast-message");
  const hintEl = document.getElementById("archive-toast-hint");
  const undoBtn = document.getElementById("archive-toast-undo");
  const closeBtn = document.getElementById("archive-toast-close");

  const isMac = /Mac|iPhone|iPad|iPod/i.test(navigator.platform || navigator.userAgent);
  const shortcutLabel = isMac ? "⌘Z" : "Ctrl+Z";
  const shortcutSpoken = isMac ? "Command+Z" : "Control+Z";

  let pendingIds = [];
  let isOpen = false;
  let isHovered = false;
  let isFocused = false;
  let timerId = null;
  let startedAt = null;
  let remainingMs = autoDismissMs;
  let announceTimer = null;
  let returnFocusEl = null;

  function isEditableTarget(el) {
    if (!(el instanceof Element)) return false;
    return (
      (el instanceof HTMLElement && el.isContentEditable) ||
      Boolean(el.closest('input, textarea, select, [contenteditable="true"], [contenteditable=""]'))
    );
  }

  function hasBlockingOverlay() {
    return Boolean(document.querySelector('[aria-modal="true"]:not([hidden]), dialog[open]'));
  }

  function isPaused() {
    return isHovered || isFocused || document.hidden;
  }

  function announcePolite(text) {
    if (!livePolite) return;
    if (announceTimer !== null) clearTimeout(announceTimer);
    // Clear then rewrite on next tick so repeated or rapid updates announce cleanly.
    livePolite.textContent = "";
    announceTimer = setTimeout(() => {
      livePolite.textContent = text;
      announceTimer = null;
    }, 50);
  }

  function clearCountdown() {
    if (timerId !== null) {
      clearTimeout(timerId);
      timerId = null;
    }
  }

  function pauseCountdown() {
    if (autoDismissMs === null) return;
    clearCountdown();
    if (startedAt !== null) {
      remainingMs = Math.max(0, remainingMs - (Date.now() - startedAt));
      startedAt = null;
    }
  }

  function resumeCountdown() {
    if (autoDismissMs === null || !isOpen || isPaused()) return;
    clearCountdown();
    if (remainingMs <= 0) {
      closeToast({ restoreFocus: toast.contains(document.activeElement) });
      return;
    }
    startedAt = Date.now();
    timerId = setTimeout(() => {
      timerId = null;
      startedAt = null;
      remainingMs = 0;
      closeToast({ restoreFocus: toast.contains(document.activeElement) });
    }, remainingMs);
  }

  function resetAndStartCountdown() {
    if (autoDismissMs === null) return;
    clearCountdown();
    startedAt = null;
    remainingMs = autoDismissMs;
    resumeCountdown();
  }

  function restoreFocusIfNeeded(shouldRestore) {
    const target = returnFocusEl;
    returnFocusEl = null;
    if (!shouldRestore) return;
    if (target && target.isConnected && typeof target.focus === "function") {
      target.focus();
      return;
    }
    const fallback = getFallbackFocusEl();
    if (fallback && typeof fallback.focus === "function") {
      fallback.focus();
    }
  }

  function formatCount(count, pastVerb) {
    return count === 1 ? `Note ${pastVerb}` : `${count} notes ${pastVerb}`;
  }

  function render() {
    const msg = formatCount(pendingIds.length, "archived");
    messageEl.textContent = msg;
    hintEl.textContent = shortcutLabel;
    undoBtn.setAttribute("aria-label", `Undo (${msg})`);
    region.hidden = false;
  }

  function closeToast({ restoreFocus = false } = {}) {
    clearCountdown();
    startedAt = null;
    remainingMs = autoDismissMs;
    isOpen = false;
    isHovered = false;
    isFocused = false;
    pendingIds = [];
    region.hidden = true;
    restoreFocusIfNeeded(restoreFocus);
  }

  function showArchived(noteId) {
    if (!isOpen) {
      pendingIds = [noteId];
      isOpen = true;
    } else if (!pendingIds.includes(noteId)) {
      pendingIds.push(noteId);
    }
    render();
    // Never call .focus() on the toast here.
    announcePolite(
      `${formatCount(pendingIds.length, "archived")}. Press ${shortcutSpoken} or F8 to undo.`
    );
    resetAndStartCountdown();
  }

  function undo({ restoreFocus = false } = {}) {
    if (!isOpen || pendingIds.length === 0) return;
    const idsToRestore = [...pendingIds];
    closeToast({ restoreFocus });
    onRestoreNotes(idsToRestore);
    announcePolite(`${formatCount(idsToRestore.length, "restored")}.`);
  }

  // Hover pause / resume
  toast.addEventListener("pointerenter", () => {
    isHovered = true;
    pauseCountdown();
  });
  toast.addEventListener("pointerleave", () => {
    isHovered = false;
    resumeCountdown();
  });

  // Focus pause / resume (only when focus truly enters or exits the toast)
  toast.addEventListener("focusin", () => {
    isFocused = true;
    pauseCountdown();
  });
  toast.addEventListener("focusout", (event) => {
    if (toast.contains(event.relatedTarget)) return;
    isFocused = false;
    resumeCountdown();
  });

  // Tab visibility pause / resume
  document.addEventListener("visibilitychange", () => {
    if (document.hidden) pauseCountdown();
    else resumeCountdown();
  });

  undoBtn.addEventListener("click", () => {
    undo({ restoreFocus: returnFocusEl !== null });
  });
  closeBtn.addEventListener("click", () => {
    closeToast({ restoreFocus: returnFocusEl !== null });
  });

  document.addEventListener("keydown", (event) => {
    if (!isOpen) return;

    // Platform Undo shortcut (never hijack text-field undo)
    const isUndoCombo =
      (isMac
        ? event.metaKey && !event.ctrlKey
        : event.ctrlKey && !event.metaKey) &&
      !event.shiftKey &&
      !event.altKey &&
      event.key.toLowerCase() === "z";

    if (isUndoCombo && !isEditableTarget(event.target)) {
      event.preventDefault();
      undo({ restoreFocus: false });
      return;
    }

    // User-initiated shortcut to jump to the active Undo button without auto-stealing focus
    if (event.key === "F8" && !event.metaKey && !event.ctrlKey && !event.altKey && !event.shiftKey) {
      event.preventDefault();
      if (!toast.contains(document.activeElement)) {
        returnFocusEl = document.activeElement;
      }
      undoBtn.focus();
      return;
    }

    // Esc dismisses from inside the toast, or globally when no modal/input owns Esc
    if (event.key === "Escape" && !event.defaultPrevented) {
      if (toast.contains(event.target)) {
        event.preventDefault();
        closeToast({ restoreFocus: true });
      } else if (!hasBlockingOverlay() && !isEditableTarget(event.target)) {
        event.preventDefault();
        closeToast({ restoreFocus: false });
      }
    }
  });

  return {
    showArchived,
    undo: () => undo({ restoreFocus: false }),
    dismiss: () => closeToast({ restoreFocus: false }),
    destroy: () => {
      clearCountdown();
      if (announceTimer !== null) clearTimeout(announceTimer);
    },
  };
}
```

> **Also keep the note-list focus safe on archive:** Because archiving removes the note card from the DOM, move focus within the list (next card, previous card, or the list container) — never let focus drop to `<body>` and never jump to the toast. Route any archive *failure* to `#live-assertive` plus a persistent inline error instead of this toast.

---

### Verification checklist before shipping

- Inspect the initial DOM before archiving: `#live-polite` (`role="status"`) and `#live-assertive` (`role="alert"`) are already mounted and empty; `#archive-toast-region` is hidden and outside both live regions.
- Archive 1 note with focus inside the note list: focus stays in the list (not stolen), `#live-polite` announces `"Note archived. Press Control+Z/Command+Z or F8 to undo."`, and the toast stays open under Option A (or pauses while hovered, focused, or in a hidden tab under Option B).
- Archive 3 notes rapidly: only **1** toast renders, positioned clear of the bottom of the sidebar, reading `"3 notes archived"`, and clicking `Undo` or pressing `Cmd/Ctrl+Z` restores all 3 notes and announces `"3 notes restored."`
- Type in a note editor and press `Cmd/Ctrl+Z` while the toast is open: native text undo runs instead of restoring the archived note.
- Press `F8`, then `Esc`: focus moves to `Undo` on `F8`, dismisses on `Esc`, and returns to the prior element (or the notes-list fallback).

---

### Follow-up notes
- Confirm Vellum Notes already has a reachable **Archive** view/filter as the durable recovery path, and swap `--sidebar-width` / theme variables to match your existing tokens.
- No Vellum Notes source files were present at the workspace root (and shell commands are blocked in this environment), so share the component path if you want this patch applied directly to the repo.
