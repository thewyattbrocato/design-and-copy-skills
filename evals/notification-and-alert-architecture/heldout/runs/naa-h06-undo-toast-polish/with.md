### Ranked fixes (user harm first)

| Priority | Current bug | Harm | Fix |
|---|---|---|---|
| **1. Data recovery & timing** | Unconditional `setTimeout(() => closeToast(), 4000)` with no pause | Slow readers, magnifier users, and keyboard users lose the Undo window; risk of perceived data loss | Default to **Option A** (persist until acted on, dismissed, or superseded; `AUTO_DISMISS_MS = null`). If auto-dismiss is required (**Option B**), use a generous starting value (`9000` ms, to test), pause remaining time on hover, keyboard focus, and hidden tab, reset on new batch additions, and keep every note recoverable in the **Archive** view. |
| **2. Live-region reliability & interruption** | Fresh `<div role="alert">` mounted on trigger and unmounted on timeout | Conditionally mounted live regions are frequently dropped by screen readers; `role="alert"` (`assertive`) interrupts routine navigation | Pre-mount **two empty containers** once in the app shell: `role="status"` (`aria-live="polite"`) for routine confirmations and `role="alert"` (`aria-live="assertive"`) strictly for failures. Keep the visual toast free of live-region roles so assistive tech does not double-announce buttons. |
| **3. Keyboard reachability & focus safety** | Users must Tab through ~40 note cards to reach **Undo** | Actionable control is practically unreachable before dismissal | Add `Cmd+Z` (macOS) / `Ctrl+Z` (other platforms) undo (skipped inside inputs/editors/IME/modals), a focus-jump shortcut (`Alt+Shift+N`, configurable) to the toast region, and `Esc` to dismiss. **Never** call `.focus()` on the toast when archiving; restore focus only when Undo or `Esc` fires while focus is inside the toast. |
| **4. Visual stacking & layout occlusion** | 3 rapid archives stack 3 separate toasts vertically over the bottom sidebar | Covers sidebar navigation/footer controls and floods attention | Keep **one toast slot** bottom-left. Deduplicate and coalesce rapid archives into a single updated bar (`"3 notes archived"` + `"Undo all"`), and offset `--archive-toast-left` past pinned sidebar footer controls if needed. |
| **5. Failure persistence** | Failures have no separate channel | Silent drop if archive or undo fails | Route archive/restore errors to the pre-mounted `role="alert"` container, pair text with a non-color icon, pause any timer, and keep the error visible until retried or dismissed. |

---

### Drop-in implementation (archive toast only)

#### 1. HTML (mount once in the app shell, never conditionally unmounted)

```html
<!-- Empty live regions pre-mounted on initial load -->
<div id="live-status" class="sr-only" role="status" aria-live="polite" aria-atomic="true"></div>
<div id="live-alert" class="sr-only" role="alert" aria-live="assertive" aria-atomic="true"></div>

<!-- Single visual toast slot (no role="alert" / aria-live here to avoid double-announcing) -->
<div
  id="archive-toast"
  class="archive-toast"
  role="region"
  aria-label="Archive notification"
  hidden
>
  <span class="archive-toast__icon" aria-hidden="true" data-icon></span>
  <span class="archive-toast__message" data-message></span>
  <button type="button" class="archive-toast__undo" data-undo>Undo</button>
  <button
    type="button"
    class="archive-toast__dismiss"
    aria-label="Dismiss notification"
    data-dismiss
  >
    ×
  </button>
</div>
```

#### 2. CSS

```css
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

.archive-toast {
  position: fixed;
  /* Set --archive-toast-left to calc(var(--sidebar-width) + 1rem) if the sidebar footer has pinned controls */
  left: var(--archive-toast-left, 1rem);
  bottom: max(1rem, env(safe-area-inset-bottom));
  z-index: 50;
  display: inline-flex;
  align-items: center;
  gap: 0.75rem;
  max-width: min(380px, calc(100vw - 2rem));
  padding: 0.625rem 0.75rem;
  border: 1px solid #4a4f59;
  border-radius: 0.5rem;
  background: #1b1d21;
  color: #f5f6f8;
  font-size: 0.875rem;
  line-height: 1.4;
  box-shadow: 0 6px 20px rgb(0 0 0 / 0.28);
}

.archive-toast[hidden] {
  display: none;
}

.archive-toast[data-error="true"] {
  border-color: #ff9c8e;
}

.archive-toast__icon {
  flex: 0 0 auto;
  font-size: 0.95rem;
  line-height: 1;
}

.archive-toast__message {
  flex: 1 1 auto;
  min-width: 0;
}

.archive-toast__undo {
  flex: 0 0 auto;
  padding: 0.25rem 0.625rem;
  border: 1px solid #9cc2ff;
  border-radius: 0.375rem;
  background: transparent;
  color: #b7d3ff;
  font: inherit;
  font-weight: 600;
  cursor: pointer;
}

.archive-toast__undo:disabled {
  opacity: 0.6;
  cursor: default;
}

.archive-toast__dismiss {
  flex: 0 0 auto;
  width: 1.75rem;
  height: 1.75rem;
  padding: 0;
  border: 1px solid transparent;
  border-radius: 0.375rem;
  background: transparent;
  color: #d0d5dd;
  font-size: 1.125rem;
  line-height: 1;
  cursor: pointer;
}

.archive-toast__undo:focus-visible,
.archive-toast__dismiss:focus-visible {
  outline: 2px solid #9cc2ff;
  outline-offset: 2px;
}

@media (prefers-reduced-motion: no-preference) {
  .archive-toast {
    transition: opacity 140ms ease;
  }
}
```

#### 3. JavaScript (framework-agnostic controller)

```js
// All numeric durations below are starting values to test — not fixed requirements.
const DEFAULT_CONFIG = {
  // Option A (safest default): null = persist until acted on, dismissed (Esc / ×), or superseded.
  // Option B (when auto-dismiss is required): e.g. 9000 (8–10 s starting value; never 3–4 s).
  autoDismissMs: 9000,
  resumeGraceMs: 1500, // minimum window after unpausing near 0 so Undo doesn't vanish mid-move
  burstAnnounceDebounceMs: 150, // coalesces rapid back-to-back archives into one announcement
  liveClearGapMs: 50, // lets repeated identical strings re-trigger screen readers
};

const NON_TEXT_INPUT_TYPES = new Set([
  "button",
  "checkbox",
  "color",
  "file",
  "hidden",
  "image",
  "radio",
  "range",
  "reset",
  "submit",
]);

function isMacPlatform() {
  const platform =
    navigator.userAgentData?.platform || navigator.platform || "";
  return /mac/i.test(platform);
}

function isEditableTarget(target) {
  if (!(target instanceof Element)) return false;
  if (target.isContentEditable) return true;
  const input = target.closest("input, textarea, select, [role='textbox']");
  if (!input) return false;
  if (input.tagName === "INPUT") {
    const type = (input.getAttribute("type") || "text").toLowerCase();
    if (NON_TEXT_INPUT_TYPES.has(type)) return false;
  }
  return (
    !input.readOnly &&
    !input.disabled &&
    input.getAttribute("aria-readonly") !== "true"
  );
}

function hasModalOpen() {
  return Boolean(
    document.querySelector(
      '[role="dialog"][aria-modal="true"], [role="alertdialog"][aria-modal="true"], dialog[open]'
    )
  );
}

export function createArchiveToast({
  toastEl = document.getElementById("archive-toast"),
  statusEl = document.getElementById("live-status"),
  alertEl = document.getElementById("live-alert"),
  onRestore, // async (notes) => void  — throw on failure so error stays visible
  onRestoreFocus, // optional (notes) => void — lets app focus restored note card
  autoDismissMs = DEFAULT_CONFIG.autoDismissMs,
  resumeGraceMs = DEFAULT_CONFIG.resumeGraceMs,
  burstAnnounceDebounceMs = DEFAULT_CONFIG.burstAnnounceDebounceMs,
  liveClearGapMs = DEFAULT_CONFIG.liveClearGapMs,
} = {}) {
  const iconEl = toastEl.querySelector("[data-icon]");
  const messageEl = toastEl.querySelector("[data-message]");
  const undoBtn = toastEl.querySelector("[data-undo]");
  const dismissBtn = toastEl.querySelector("[data-dismiss]");

  const isMac = isMacPlatform();
  const undoKeyLabel = isMac ? "Command+Z" : "Control+Z";

  let pendingNotes = [];
  let isOpen = false;
  let isUndoing = false;
  let hasError = false;
  let isPointerInside = false;
  let isFocusInside = false;
  let isDocumentHidden = document.hidden;
  let returnFocusEl = null;

  let dismissTimerId = null;
  let startedAt = 0;
  let remainingMs = autoDismissMs ?? 0;

  let burstDebounceId = null;
  const liveStates = new Map([
    [statusEl, { seq: 0, timerId: null }],
    [alertEl, { seq: 0, timerId: null }],
  ]);

  function shouldPause() {
    return (
      hasError ||
      isUndoing ||
      isPointerInside ||
      isFocusInside ||
      isDocumentHidden
    );
  }

  function syncPausedAttr() {
    toastEl.dataset.paused = String(shouldPause());
  }

  function injectLive(el, message) {
    const state = liveStates.get(el);
    if (!state) return;
    state.seq += 1;
    const seq = state.seq;
    clearTimeout(state.timerId);
    el.textContent = "";
    state.timerId = setTimeout(() => {
      if (state.seq === seq) {
        el.textContent = message;
      }
    }, liveClearGapMs);
  }

  function cancelPendingStatus() {
    clearTimeout(burstDebounceId);
    burstDebounceId = null;
  }

  function clearDismissTimer() {
    clearTimeout(dismissTimerId);
    dismissTimerId = null;
  }

  function pauseTimer() {
    if (dismissTimerId !== null) {
      clearDismissTimer();
      remainingMs = Math.max(0, remainingMs - (Date.now() - startedAt));
    }
    syncPausedAttr();
  }

  function startTimer(durationMs) {
    clearDismissTimer();
    if (autoDismissMs === null || !isOpen) {
      syncPausedAttr();
      return;
    }
    remainingMs = durationMs;
    if (shouldPause()) {
      syncPausedAttr();
      return;
    }
    startedAt = Date.now();
    syncPausedAttr();
    dismissTimerId = setTimeout(() => {
      dismissTimerId = null;
      remainingMs = 0;
      closeToast({ restoreFocus: false });
    }, remainingMs);
  }

  function resumeTimer() {
    if (autoDismissMs === null || !isOpen || shouldPause() || dismissTimerId !== null) {
      syncPausedAttr();
      return;
    }
    const nextMs = Math.max(remainingMs, resumeGraceMs);
    startTimer(nextMs);
  }

  function renderToast() {
    const count = pendingNotes.length;
    toastEl.dataset.error = String(hasError);

    if (hasError) {
      iconEl.textContent = "!";
      undoBtn.textContent = count > 1 ? "Retry all" : "Retry";
    } else {
      iconEl.textContent = "✓";
      messageEl.textContent =
        count === 1 ? "Note archived" : `${count} notes archived`;
      undoBtn.textContent = count === 1 ? "Undo" : "Undo all";
    }

    undoBtn.disabled = isUndoing;
    toastEl.hidden = !isOpen;
    syncPausedAttr();
  }

  function scheduleBurstAnnouncement() {
    cancelPendingStatus();
    burstDebounceId = setTimeout(() => {
      burstDebounceId = null;
      if (!isOpen || hasError) return;
      const count = pendingNotes.length;
      const msg =
        count === 1
          ? `Note archived. Press ${undoKeyLabel} to undo.`
          : `${count} notes archived. Press ${undoKeyLabel} to undo all.`;
      injectLive(statusEl, msg);
    }, burstAnnounceDebounceMs);
  }

  function closeToast({ restoreFocus = false, restoredNotes = null } = {}) {
    clearDismissTimer();
    cancelPendingStatus();
    const targetToRestore = returnFocusEl;

    isOpen = false;
    hasError = false;
    isUndoing = false;
    isPointerInside = false;
    isFocusInside = false;
    pendingNotes = [];
    returnFocusEl = null;
    toastEl.hidden = true;
    toastEl.dataset.error = "false";
    syncPausedAttr();

    if (restoreFocus) {
      if (targetToRestore && document.contains(targetToRestore)) {
        targetToRestore.focus();
      } else if (restoredNotes?.length && onRestoreFocus) {
        onRestoreFocus(restoredNotes);
      }
    }
  }

  // Call after the note has already been moved into the durable Archive view.
  function notifyArchived(note) {
    if (!note || note.id == null) return;
    if (!pendingNotes.some((item) => item.id === note.id)) {
      pendingNotes.push(note);
    }
    hasError = false;
    isOpen = true;
    renderToast();
    // Never call .focus() here.
    scheduleBurstAnnouncement();
    startTimer(autoDismissMs ?? 0);
  }

  // Call if archiving fails: never auto-dismiss and announce assertively.
  function reportArchiveError(message = "Couldn't archive note. Try again.") {
    cancelPendingStatus();
    clearDismissTimer();
    hasError = true;
    isOpen = true;
    messageEl.textContent = message;
    renderToast();
    injectLive(alertEl, message);
  }

  async function undoArchive() {
    if (!isOpen || isUndoing || pendingNotes.length === 0) return;
    const toRestore = pendingNotes.slice();
    const wasFocusInside = toastEl.contains(document.activeElement);

    isUndoing = true;
    hasError = false;
    pauseTimer();
    renderToast();

    try {
      await onRestore?.(toRestore);
      closeToast({ restoreFocus: wasFocusInside, restoredNotes: toRestore });
      injectLive(
        statusEl,
        toRestore.length === 1
          ? "Note restored."
          : `${toRestore.length} notes restored.`
      );
    } catch {
      isUndoing = false;
      hasError = true;
      clearDismissTimer();
      messageEl.textContent =
        toRestore.length === 1
          ? "Couldn't restore note. Retry or open Archive."
          : "Couldn't restore notes. Retry or open Archive.";
      renderToast();
      injectLive(alertEl, messageEl.textContent);
    }
  }

  function handlePointerEnter() {
    isPointerInside = true;
    pauseTimer();
  }

  function handlePointerLeave() {
    isPointerInside = false;
    resumeTimer();
  }

  function handleFocusIn(event) {
    if (!toastEl.contains(event.relatedTarget)) {
      if (event.relatedTarget instanceof HTMLElement) {
        returnFocusEl = event.relatedTarget;
      }
      isFocusInside = true;
      pauseTimer();
    }
  }

  function handleFocusOut(event) {
    if (!toastEl.contains(event.relatedTarget)) {
      isFocusInside = false;
      resumeTimer();
    }
  }

  function handleVisibilityChange() {
    isDocumentHidden = document.hidden;
    if (isDocumentHidden) {
      pauseTimer();
    } else {
      resumeTimer();
    }
  }

  function handleKeyDown(event) {
    if (!isOpen || event.defaultPrevented || event.isComposing || hasModalOpen()) {
      return;
    }

    // Esc dismisses the toast without undoing (notes remain in Archive).
    if (event.key === "Escape") {
      event.preventDefault();
      closeToast({ restoreFocus: toastEl.contains(document.activeElement) });
      return;
    }

    // Dedicated focus-jump shortcut (Alt+Shift+N) — check against existing app shortcuts.
    if (event.altKey && event.shiftKey && !event.ctrlKey && !event.metaKey && event.code === "KeyN") {
      if (!toastEl.contains(document.activeElement) && document.activeElement instanceof HTMLElement) {
        returnFocusEl = document.activeElement;
      }
      event.preventDefault();
      undoBtn.focus();
      return;
    }

    // Platform Undo shortcut (Cmd+Z on macOS, Ctrl+Z elsewhere) when no text field owns undo.
    const undoModifier = isMac
      ? event.metaKey && !event.ctrlKey
      : event.ctrlKey && !event.metaKey;
    if (
      undoModifier &&
      !event.shiftKey &&
      !event.altKey &&
      event.key.toLowerCase() === "z" &&
      !isEditableTarget(event.target) &&
      pendingNotes.length > 0
    ) {
      event.preventDefault();
      undoArchive();
    }
  }

  function handleUndoClick() {
    undoArchive();
  }

  function handleDismissClick() {
    closeToast({ restoreFocus: toastEl.contains(document.activeElement) });
  }

  toastEl.addEventListener("pointerenter", handlePointerEnter);
  toastEl.addEventListener("pointerleave", handlePointerLeave);
  toastEl.addEventListener("focusin", handleFocusIn);
  toastEl.addEventListener("focusout", handleFocusOut);
  undoBtn.addEventListener("click", handleUndoClick);
  dismissBtn.addEventListener("click", handleDismissClick);
  document.addEventListener("visibilitychange", handleVisibilityChange);
  document.addEventListener("keydown", handleKeyDown);

  return {
    notifyArchived,
    reportArchiveError,
    undoArchive,
    dismiss: () => closeToast({ restoreFocus: toastEl.contains(document.activeElement) }),
    destroy() {
      clearDismissTimer();
      cancelPendingStatus();
      for (const state of liveStates.values()) {
        clearTimeout(state.timerId);
      }
      toastEl.removeEventListener("pointerenter", handlePointerEnter);
      toastEl.removeEventListener("pointerleave", handlePointerLeave);
      toastEl.removeEventListener("focusin", handleFocusIn);
      toastEl.removeEventListener("focusout", handleFocusOut);
      undoBtn.removeEventListener("click", handleUndoClick);
      dismissBtn.removeEventListener("click", handleDismissClick);
      document.removeEventListener("visibilitychange", handleVisibilityChange);
      document.removeEventListener("keydown", handleKeyDown);
    },
  };
}
```

---

### Behavioral checks before shipping

- **Durable recovery path:** Keep every archived note accessible in Vellum Notes' **Archive** view so missing, dismissing, or superseding the toast never causes data loss. Dismissing clears `pendingNotes` so a later `Cmd/Ctrl+Z` does not unexpectedly restore a dismissed batch.
- **No vertical stacking:** Archiving 3 notes rapidly updates the single slot from `"Note archived"` / `"Undo"` to `"3 notes archived"` / `"Undo all"`, deduplicates repeated IDs, and emits one coalesced polite announcement.
- **Option A vs Option B:** If you prefer zero time pressure (safest for WCAG 2.2.1), instantiate with `{ autoDismissMs: null }` so the bar persists until clicked, dismissed (`Esc` or `×`), or superseded.
- **Optional zero-distance alternative:** If you ever want Tab-only users to avoid shortcuts too, an inline row placeholder (`"Note archived · Undo"`) at the removed card's position works alongside the pre-mounted live region.

No Vellum Notes source files were found at the checked paths and directory listing is blocked here, so point me to the archive toast file if you want this applied as a patch.
Confirm whether you want Option A (`autoDismissMs: null`, safest default) or Option B (`9000` ms starting value with pause/resume) wired as the default, and whether `Alt+Shift+N` collides with any existing Vellum Notes shortcut.
